from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import json

from database import engine, Base, get_db
from scheduler import start_scheduler
from models import User, Note, NoteLink, Flashcard, Expense
from auth import get_password_hash, verify_password, create_access_token
from pydantic import BaseModel
from ai.agent import create_chat_session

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

# --- WebSocket Chat ---
@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    await websocket.accept()
    
    # Initialize a new chat session for this connection
    chat_session = create_chat_session()
    
    try:
        while True:
            # Receive message from frontend
            data = await websocket.receive_text()
            try:
                message_data = json.loads(data)
                user_message = message_data.get("message", "")
            except json.JSONDecodeError:
                user_message = data
                
            if not user_message:
                continue
                
            # Send to Gemini and stream response back
            # In google-genai SDK, chat.send_message_stream returns an iterable of chunks
            # If the model decides to call a tool, the SDK handles the execution automatically
            # and then returns the final text response.
            try:
                response_stream = chat_session.send_message_stream(user_message)
                for chunk in response_stream:
                    if chunk.text:
                        await websocket.send_text(json.dumps({"type": "chunk", "text": chunk.text}))
                        
                # Signal end of message
                await websocket.send_text(json.dumps({"type": "end"}))
            except Exception as e:
                print(f"Error in Gemini API: {e}")
                await websocket.send_text(json.dumps({"type": "error", "text": str(e)}))
                
    except WebSocketDisconnect:
        print("Client disconnected")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
