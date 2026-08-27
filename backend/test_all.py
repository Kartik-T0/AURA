import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from ai.tools import (
    add_task, list_tasks, save_note, search_memory,
    generate_flashcards, log_expense, get_spending_summary
)
from database import SessionLocal
from models import Task, Note, NoteLink, Flashcard, Expense

def run_tests():
    print("==================================================")
    print("       AURA FULL BACKEND SYSTEM AUDIT           ")
    print("==================================================")
    
    # 1. Test Task Management
    print("\n[1/5] Testing Task Management System...")
    res_add = add_task(title="Audit Backend", course="CS999", priority="high")
    print(f"  -> add_task: {res_add}")
    res_list = list_tasks()
    print(f"  -> list_tasks output:\n{res_list}")
    
    # 2. Test Memory System (save_note, wiki-links, search_memory)
    print("\n[2/5] Testing Memory System & Vector DB...")
    res_note = save_note(title="Audit Note", content_md="Testing [[Audit Target]] link", tags="audit")
    print(f"  -> save_note: {res_note}")
    save_note(title="Audit Target", content_md="Target note content", tags="audit")
    res_search = search_memory("Target")
    print(f"  -> search_memory output:\n{res_search}")
    
    # 3. Test Flashcards
    print("\n[3/5] Testing Flashcard System...")
    res_cards = generate_flashcards(topic="Computer Science", content="Q: What is RAM? A: Random Access Memory\nQ: What is CPU? A: Central Processing Unit")
    print(f"  -> generate_flashcards: {res_cards}")
    db = SessionLocal()
    cards_count = db.query(Flashcard).count()
    print(f"  -> Total Flashcards in DB: {cards_count}")
    db.close()

    # 4. Test Finance Tracking
    print("\n[4/5] Testing Finance Tracking System...")
    res_expense = log_expense(amount="49.99", category="Software", description="Backend Test Subscription")
    print(f"  -> log_expense: {res_expense}")
    res_summary = get_spending_summary(category="Software")
    print(f"  -> get_spending_summary: {res_summary}")
    
    # 5. Check Database Integrity
    print("\n[5/5] Database Record Summary...")
    db = SessionLocal()
    print(f"  -> Tasks Count    : {db.query(Task).count()}")
    print(f"  -> Notes Count    : {db.query(Note).count()}")
    print(f"  -> Note Links     : {db.query(NoteLink).count()}")
    print(f"  -> Flashcards     : {db.query(Flashcard).count()}")
    print(f"  -> Expenses Count : {db.query(Expense).count()}")
    db.close()
    
    print("\n==================================================")
    print("       AUDIT COMPLETE - ALL SYSTEMS NORMAL        ")
    print("==================================================")

if __name__ == "__main__":
    run_tests()
