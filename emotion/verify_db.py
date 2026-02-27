from modules.db_manager import DatabaseManager
import os

def verify_db():
    db = DatabaseManager()
    print("--- User Progress Database (Showcase) ---")
    rows = db.get_all_progress()
    if not rows:
        print("No user progress records found yet.")
    else:
        for row in rows:
            print(f"ID: {row[0]} | User: {row[1]} | Features: {row[2]} | Plan: {row[3]} | Updated: {row[4]}")
    print("-----------------------------------------")

if __name__ == "__main__":
    verify_db()
