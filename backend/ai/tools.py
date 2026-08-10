import json
import re
from datetime import datetime, timedelta
from database import SessionLocal, chroma_client
from models import Task, Note, NoteLink, Flashcard, Expense
from calendar_service import get_calendar_service

# Initialize ChromaDB collection
try:
    memory_collection = chroma_client.get_collection(name="aura_memory")
except Exception:
    memory_collection = chroma_client.create_collection(name="aura_memory")

def add_task(title: str, course: str = None, due_date: str = None, priority: str = "medium") -> str:
    """Creates a new task or deadline.
    Args:
        title: The description or title of the task.
        course: The course name this task belongs to, e.g. "Physics", "Math".
        due_date: The due date in ISO format, e.g. "2026-08-10T12:00:00".
        priority: "low", "medium", or "high".
    """
    db = SessionLocal()
    try:
        parsed_date = None
        if due_date:
            try:
                parsed_date = datetime.fromisoformat(due_date)
            except ValueError:
                pass
        
        task = Task(title=title, course=course, due_date=parsed_date, priority=priority)
        db.add(task)
        db.commit()
        db.refresh(task)
        return f"Task '{title}' added successfully with ID {task.id}."
    except Exception as e:
        return f"Failed to add task: {str(e)}"
    finally:
        db.close()

def list_tasks(status: str = None, course: str = None) -> str:
    """Retrieves tasks from the database.
    Args:
        status: Filter by status ("pending" or "completed").
        course: Filter by course name.
    """
    db = SessionLocal()
    try:
        query = db.query(Task)
        if status:
            query = query.filter(Task.status == status)
        if course:
            query = query.filter(Task.course == course)
        tasks = query.all()
        
        if not tasks:
            return "No tasks found."
            
        result = []
        for t in tasks:
            due = t.due_date.strftime("%Y-%m-%d") if t.due_date else "No due date"
            result.append(f"[{t.id}] {t.title} ({t.course or 'General'}) - Due: {due} - Priority: {t.priority} - Status: {t.status}")
        return "\n".join(result)
    except Exception as e:
        return f"Failed to list tasks: {str(e)}"
    finally:
        db.close()

def save_note(title: str, content_md: str, tags: str = "") -> str:
    """Creates a permanent memory note from the conversation and saves it to the second brain.
    Args:
        title: The title of the note.
        content_md: The content in markdown format.
        tags: Comma-separated list of tags.
    """
    db = SessionLocal()
    try:
        note = Note(title=title, content_md=content_md, tags=tags)
        db.add(note)
        db.commit()
        db.refresh(note)
        
        # Parse [[wiki-links]]
        links = re.findall(r'\[\[(.*?)\]\]', content_md)
        for link_title in links:
            # Find the target note (fuzzy match could be added here)
            target_note = db.query(Note).filter(Note.title == link_title).first()
            if target_note:
                note_link = NoteLink(from_note_id=note.id, to_note_id=target_note.id)
                db.add(note_link)
        
        db.commit()
        
        # Add to ChromaDB for semantic search
        doc_id = f"note_{note.id}"
        memory_collection.add(
            documents=[content_md],
            metadatas=[{"title": title, "tags": tags, "type": "note"}],
            ids=[doc_id]
        )
        return f"Note '{title}' saved successfully to memory. Extracted links: {links}"
    except Exception as e:
        return f"Failed to save note: {str(e)}"
    finally:
        db.close()

def search_memory(query: str, top_k: int = 3) -> str:
    """Semantic search over saved notes and past memories.
    Args:
        query: The search query or concept to find.
        top_k: Number of results to return.
    """
    try:
        results = memory_collection.query(
            query_texts=[query],
            n_results=top_k
        )
        
        if not results['documents'] or not results['documents'][0]:
            return "No relevant memories found."
            
        memories = []
        for i, doc in enumerate(results['documents'][0]):
            meta = results['metadatas'][0][i]
            memories.append(f"--- Memory {i+1} ---\nTitle: {meta.get('title')}\nContent: {doc}")
            
        return "\n".join(memories)
    except Exception as e:
        return f"Failed to search memory: {str(e)}"

def get_calendar_events(time_min: str = None, max_results: int = 10) -> str:
    """Retrieves upcoming events from the user's Google Calendar.
    Args:
        time_min: ISO format time to start fetching from. Defaults to now.
        max_results: Max number of events to return.
    """
    try:
        service = get_calendar_service()
        now = time_min or datetime.utcnow().isoformat() + 'Z'  # 'Z' indicates UTC time
        events_result = service.events().list(
            calendarId='primary', timeMin=now,
            maxResults=max_results, singleEvents=True,
            orderBy='startTime'
        ).execute()
        events = events_result.get('items', [])
        
        if not events:
            return "No upcoming events found."
            
        result = []
        for event in events:
            start = event['start'].get('dateTime', event['start'].get('date'))
            result.append(f"{start}: {event['summary']}")
        return "\n".join(result)
    except Exception as e:
        return f"Failed to retrieve calendar events: {str(e)}"

def create_calendar_event(summary: str, start_time: str, end_time: str) -> str:
    """Creates a new event in the user's Google Calendar.
    Args:
        summary: Event title.
        start_time: ISO format start time (e.g. 2026-08-10T15:00:00Z)
        end_time: ISO format end time (e.g. 2026-08-10T16:00:00Z)
    """
    try:
        service = get_calendar_service()
        event = {
            'summary': summary,
            'start': {'dateTime': start_time},
            'end': {'dateTime': end_time},
        }
        event = service.events().insert(calendarId='primary', body=event).execute()
        return f"Event created: {event.get('htmlLink')}"
    except Exception as e:
        return f"Failed to create event: {str(e)}"

def generate_flashcards(topic: str, content: str) -> str:
    """Generates flashcards for a specific topic based on content.
    Args:
        topic: The general topic or category.
        content: The text content to generate flashcards from. (Ideally 3-5 QA pairs)
    """
    db = SessionLocal()
    try:
        # We simulate the LLM having already extracted QA pairs in the `content` argument.
        # Expecting content to be formatted roughly as Q: ... A: ...
        pairs = content.split("Q:")
        added = 0
        for p in pairs:
            if "A:" in p:
                q, a = p.split("A:", 1)
                card = Flashcard(topic=topic, front=q.strip(), back=a.strip())
                db.add(card)
                added += 1
        db.commit()
        return f"Successfully generated {added} flashcards for {topic}."
    except Exception as e:
        return f"Failed to generate flashcards: {str(e)}"
    finally:
        db.close()

def log_expense(amount: str, category: str, description: str = "") -> str:
    """Logs a new expense.
    Args:
        amount: The monetary amount (e.g. 15.50).
        category: The category (e.g. Food, Utilities, Entertainment).
        description: Details of the purchase.
    """
    db = SessionLocal()
    try:
        exp = Expense(amount=amount, category=category, description=description)
        db.add(exp)
        db.commit()
        return f"Logged expense: ${amount} for {category} ({description})"
    except Exception as e:
        return f"Failed to log expense: {str(e)}"
    finally:
        db.close()

def get_spending_summary(category: str = None) -> str:
    """Retrieves total spending, optionally filtered by category.
    Args:
        category: Optional category to filter by.
    """
    db = SessionLocal()
    try:
        query = db.query(Expense)
        if category:
            query = query.filter(Expense.category == category)
        expenses = query.all()
        
        total = sum(float(e.amount) for e in expenses)
        cat_str = category if category else "All categories"
        return f"Total spending for {cat_str}: ${total:.2f}"
    except Exception as e:
        return f"Failed to calculate spending: {str(e)}"
    finally:
        db.close()

# List of tools to pass to Gemini
aura_tools = [add_task, list_tasks, save_note, search_memory, get_calendar_events, create_calendar_event, generate_flashcards, log_expense, get_spending_summary]
