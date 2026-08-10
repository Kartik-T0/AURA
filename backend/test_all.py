import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ai.tools import add_task, list_tasks, save_note, search_memory
from database import SessionLocal
from models import Task, Note, NoteLink

def run_tests():
    print("--- Testing Phase 1 & 2 Features ---")
    
    # 1. Test Task Management
    print("\n1. Testing add_task...")
    res = add_task(title="Test Task A", course="CS101", priority="high")
    print(res)
    
    print("\n2. Testing list_tasks...")
    res = list_tasks()
    print(res)
    
    # 2. Test Memory System (save_note, search_memory, links)
    print("\n3. Testing save_note with [[wiki-links]]...")
    content = "This is a note about [[Quantum Physics]] and [[Relativity]]."
    res = save_note(title="Physics Intro", content_md=content, tags="physics,intro")
    print(res)
    
    # Save target notes so we can test fuzzy matching or at least exact matching of links
    save_note(title="Quantum Physics", content_md="Quantum stuff", tags="physics")
    save_note(title="Relativity", content_md="Relativity stuff", tags="physics")
    
    # Re-save to trigger linking now that targets exist
    content2 = "This note references [[Quantum Physics]] and [[Relativity]]."
    res = save_note(title="Physics Advanced", content_md=content2, tags="physics,advanced")
    print(res)
    
    print("\n4. Verifying NoteLinks in Database...")
    db = SessionLocal()
    links = db.query(NoteLink).all()
    for l in links:
        print(f"Link from Note {l.from_note_id} to Note {l.to_note_id}")
    
    print("\n5. Testing search_memory...")
    res = search_memory("Quantum")
    print(res)

if __name__ == "__main__":
    run_tests()
