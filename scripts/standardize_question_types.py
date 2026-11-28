"""
scripts/standardize_question_types.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Standardizes all questions where question_type == 'code' to 'code_snippet'
across mcq_service.db, seed_data.py, and cached dataset files.
"""

import json
import sqlite3
import sys
from pathlib import Path

# Add project root to sys.path
sys.path.insert(0, str(Path(__file__).parent.parent))

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


def standardize_database():
    db_path = Path(__file__).parent.parent / "mcq_service.db"
    conn = sqlite3.connect(db_path)
    c = conn.cursor()

    # Update questions in DB
    c.execute("UPDATE questions SET question_type = 'code_snippet' WHERE question_type = 'code'")
    conn.commit()

    # Query breakdown
    c.execute("""
        SELECT domain, question_type, COUNT(*)
        FROM questions
        GROUP BY domain, question_type
        ORDER BY domain, question_type
    """)
    rows = c.fetchall()

    c.execute("SELECT COUNT(*) FROM questions")
    total = c.fetchone()[0]

    conn.close()

    # Also standardize cached JSON files
    hf_cache = Path(__file__).parent.parent / "hf_ingested_questions.json"
    if hf_cache.exists():
        with open(hf_cache, "r", encoding="utf-8") as f:
            hf_data = json.load(f)
        for item in hf_data:
            if item.get("question_type") == "code":
                item["question_type"] = "code_snippet"
        with open(hf_cache, "w", encoding="utf-8") as f:
            json.dump(hf_data, f, indent=2, ensure_ascii=False)

    code_cache = Path(__file__).parent.parent / "code_snippet_questions.json"
    if code_cache.exists():
        with open(code_cache, "r", encoding="utf-8") as f:
            code_data = json.load(f)
        for item in code_data:
            if item.get("question_type") == "code":
                item["question_type"] = "code_snippet"
        with open(code_cache, "w", encoding="utf-8") as f:
            json.dump(code_data, f, indent=2, ensure_ascii=False)

    print("\n" + "=" * 65)
    print("🎉 STANDARDIZED QUESTION BANK BREAKDOWN TABLE")
    print(f"   TOTAL QUESTIONS IN DATABASE: {total}")
    print("=" * 65)

    print(f"\n{'Domain':<24} | {'Question Type':<16} | {'Count':<6}")
    print("-" * 52)
    for d, qt, cnt in rows:
        print(f"{d:<24} | {qt:<16} | {cnt:<6}")
    print("-" * 52)
    print(f"{'TOTAL':<24} | {'ALL':<16} | {total:<6}\n")

    return rows, total


if __name__ == "__main__":
    standardize_database()
