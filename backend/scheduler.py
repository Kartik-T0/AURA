import time
import json
from apscheduler.schedulers.background import BackgroundScheduler
from ai.agent import create_chat_session
from database import SessionLocal
from models import Task, Note
from ai.tools import search_memory, get_calendar_events

def run_daily_briefing():
    print("Running daily briefing...")
    db = SessionLocal()
    try:
        # Fetch active tasks
        tasks = db.query(Task).filter(Task.status == "pending").limit(5).all()
        task_summaries = [t.title for t in tasks]
        
        # Fetch upcoming events
        events = get_calendar_events(max_results=3)
        
        # Pull a resurfaced note
        # A simple approach: grab the oldest note or a random note to resurface
        note = db.query(Note).order_by(Note.updated_at.asc()).first()
        resurfaced = note.title if note else "No notes available."
        
        # In a full implementation, you'd send this to Gemini to generate a 
        # nice summary and push it via WebSocket to the frontend.
        # For Phase 2 MVP, we log it to console or save it to a Briefing table.
        briefing = {
            "tasks": task_summaries,
            "events": events,
            "resurfaced_note": resurfaced
        }
        print("Daily Briefing Assembled:", json.dumps(briefing, indent=2))
        
    except Exception as e:
        print(f"Error in daily briefing: {e}")
    finally:
        db.close()

def start_scheduler():
    scheduler = BackgroundScheduler()
    # Run daily at 7:30 AM
    scheduler.add_job(run_daily_briefing, 'cron', hour=7, minute=30)
    scheduler.start()
    print("Scheduler started. Daily briefing set for 07:30 AM.")
