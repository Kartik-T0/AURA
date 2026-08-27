from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, HTTPException, status, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import json
import os
import shutil

from database import engine, Base, get_db
from scheduler import start_scheduler
from models import User, Note, NoteLink, Flashcard, Expense
from auth import get_password_hash, verify_password, create_access_token
from pydantic import BaseModel
from ai.agent import create_chat_session, client

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AURA Backend API")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Start the background scheduler
start_scheduler()

class UserCreate(BaseModel):
    username: str
    password: str

@app.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    hashed_password = get_password_hash(user.password)
    new_user = User(username=user.username, hashed_password=hashed_password)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User registered successfully"}

@app.post("/token")
def login_for_access_token(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password")
    
    access_token = create_access_token(data={"sub": db_user.username})
    return {"access_token": access_token, "token_type": "bearer"}

# --- Notes / Memory API ---
@app.get("/notes")
def get_all_notes(db: Session = Depends(get_db)):
    notes = db.query(Note).all()
    links = db.query(NoteLink).all()
    
    # Format for react-force-graph-2d
    graph_data = {
        "nodes": [{"id": str(n.id), "name": n.title, "val": 1} for n in notes],
        "links": [{"source": str(l.from_note_id), "target": str(l.to_note_id)} for l in links]
    }
    return graph_data

# --- Study & Productivity API ---
@app.get("/flashcards")
def get_due_flashcards(db: Session = Depends(get_db)):
    # In MVP, just return all cards for simplicity
    cards = db.query(Flashcard).all()
    return cards

@app.get("/expenses")
def get_expenses(db: Session = Depends(get_db)):
    expenses = db.query(Expense).order_by(Expense.date.desc()).limit(10).all()
    return expenses

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    os.makedirs("uploads", exist_ok=True)
    file_location = f"uploads/{file.filename}"
    with open(file_location, "wb+") as file_object:
        shutil.copyfileobj(file.file, file_object)
    
    # Upload to Gemini File API
    gemini_file = client.files.upload(file=file_location)
    
    # gemini_file.name is the internal URI/ID used by Gemini
    return {"filename": file.filename, "file_uri": gemini_file.name}

# --- WebSocket Chat ---
@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    import asyncio
    await websocket.accept()
    
    # Initialize a new chat session for this connection
    try:
        chat_session = create_chat_session()
    except Exception as e:
        print(f"Failed to create chat session: {e}")
        await websocket.send_text(json.dumps({"type": "error", "text": f"Failed to initialize AI: {str(e)}"}))
        await websocket.close()
        return
    
    try:
        while True:
            # Receive message from frontend
            data = await websocket.receive_text()
            try:
                message_data = json.loads(data)
                user_message = message_data.get("message", "")
                file_uri = message_data.get("file_uri", None)
            except json.JSONDecodeError:
                user_message = data
                file_uri = None
                
            if not user_message and not file_uri:
                continue
                
            try:
                if file_uri:
                    gemini_file = client.files.get(name=file_uri)
                    content_to_send = [gemini_file, user_message] if user_message else [gemini_file]
                else:
                    content_to_send = user_message
                
                print(f"[AURA] Sending to Gemini: {repr(content_to_send)[:200]}")
                
                # Run synchronous Gemini SDK call in a thread to avoid blocking
                def get_response():
                    response = chat_session.send_message(content_to_send)
                    return response
                
                response = await asyncio.to_thread(get_response)
                
                print(f"[AURA] Response object: {response}")
                print(f"[AURA] Response text: {repr(response.text)[:500] if response.text else 'None'}")
                
                reply_text = response.text or "(AURA processed your request but returned no text.)"
                await websocket.send_text(json.dumps({"type": "chunk", "text": reply_text}))
                        
                # Signal end of message
                await websocket.send_text(json.dumps({"type": "end"}))
            except Exception as e:
                import traceback
                traceback.print_exc()
                print(f"Error in Gemini API: {e}")
                await websocket.send_text(json.dumps({"type": "chunk", "text": f"⚠️ AURA Error: {str(e)}"}))
                await websocket.send_text(json.dumps({"type": "end"}))
                
    except WebSocketDisconnect:
        print("Client disconnected")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
