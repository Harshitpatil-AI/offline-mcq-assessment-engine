"""
scripts/build_hf_dataset.py
~~~~~~~~~~~~~~~~~~~~~~~~~~~
Fetches 50 questions per domain from Hugging Face Datasets:
  - AIML: 50 from 'cais/mmlu' (machine_learning)
  - DataScience: 50 from 'cais/mmlu' (econometrics)
  - SoftwareEngineering: 50 from 'cais/mmlu' (college_computer_science)
  - CyberSecurity: 50 from 'cais/mmlu' (computer_security)
  - Aptitude: 50 Python output prediction MCQs adapted from 'google-research-datasets/mbpp'

Inserts into SQLite mcq_service.db safely with duplicate checks.
Generates an exported JSON / seed list for seed_data.py.
"""

import ast
import json
import logging
import os
import random
import re
import sys
from pathlib import Path

# Ensure project root is in sys.path
sys.path.insert(0, str(Path(__file__).parent.parent))

from datasets import load_dataset
from sqlalchemy import create_engine, select, func
from sqlalchemy.orm import sessionmaker

from app.core.config import get_settings
from app.models.question import Question, DomainEnum, DifficultyEnum, QuestionTypeEnum, SourceEnum

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(message)s")
logger = logging.getLogger(__name__)

# Fix stdout encoding on Windows
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")


def generate_mbpp_distractors(expected_val_str: str) -> list[str]:
    """Generates 3 plausible distractor strings based on the expected result."""
    s = expected_val_str.strip()
    
    # Try parsing as python literal
    try:
        val = ast.literal_eval(s)
    except Exception:
        val = s

    distractors = set()

    if isinstance(val, bool):
        distractors.add(str(not val))
        distractors.add("None")
        distractors.add("TypeError: unsupported operand")
    elif isinstance(val, int):
        distractors.add(str(val + 1))
        distractors.add(str(val - 1))
        distractors.add(str(val * 2 if val != 0 else val + 2))
        distractors.add(str(0 if val != 0 else 1))
    elif isinstance(val, float):
        distractors.add(str(round(val + 1.0, 2)))
        distractors.add(str(round(val - 1.0, 2)))
        distractors.add(str(round(val * 1.5, 2)))
        distractors.add("0.0")
    elif isinstance(val, str):
        if len(val) > 1:
            distractors.add(repr(val[:-1]))
            distractors.add(repr(val.upper() if val != val.upper() else val.lower()))
            distractors.add(repr(val + "!"))
            distractors.add(repr(val[::-1]))
        else:
            distractors.add(repr(val + "x"))
            distractors.add(repr(""))
            distractors.add(repr("None"))
    elif isinstance(val, list):
        if len(val) > 1:
            distractors.add(repr(val[::-1]))
            distractors.add(repr(val[:-1]))
            distractors.add(repr(val + [val[0]]))
        else:
            distractors.add(repr([]))
            distractors.add(repr(val + [0]))
            distractors.add(repr([None]))
    elif isinstance(val, tuple):
        if len(val) > 1:
            distractors.add(repr(val[::-1]))
            distractors.add(repr(val[:-1]))
            distractors.add(repr(val + (val[0],)))
        else:
            distractors.add(repr(()))
            distractors.add(repr(val + (0,)))
    elif isinstance(val, dict):
        distractors.add(repr({}))
        distractors.add(repr({"result": True}))
        distractors.add("None")
    else:
        distractors.add("None")
        distractors.add("Error: IndexError")
        distractors.add("Error: ValueError")

    # Remove the expected value if accidentally added
    distractors.discard(s)
    distractors.discard(repr(val))

    # Fill up to 3 distractors
    fallback_pool = ["None", "0", "-1", "[]", "{}", "IndexError: list index out of range", "TypeError", "ValueError"]
    for fb in fallback_pool:
        if len(distractors) >= 3:
            break
        if fb != s and fb != repr(val):
            distractors.add(fb)

    return list(distractors)[:3]


def fetch_and_build_questions() -> list[dict]:
    all_new_questions = []

    # ──────────────────────────────────────────────────────────────────────────
    # 1. AIML (50 from cais/mmlu machine_learning)
    # ──────────────────────────────────────────────────────────────────────────
    logger.info("Fetching 50 questions for AIML from cais/mmlu (machine_learning)...")
    ds_ml = load_dataset("cais/mmlu", "machine_learning", split="test")
    ml_count = 0
    for row in ds_ml:
        if ml_count >= 50:
            break
        q_text = row["question"].strip()
        choices = [str(c).strip() for c in row["choices"]]
        answer_idx = int(row["answer"])
        if len(choices) != 4 or answer_idx < 0 or answer_idx > 3:
            continue
        
        # Check if question has code
        q_type = "code" if ("```" in q_text or "def " in q_text or "import " in q_text) else "theory"
        correct_answer_str = choices[answer_idx]
        
        all_new_questions.append({
            "domain": "AIML",
            "question_type": q_type,
            "sub_topic": "Machine Learning & Neural Networks",
            "difficulty": "medium",
            "question_text": q_text,
            "options": choices,
            "correct_option_index": answer_idx,
            "explanation": f"The correct answer is: '{correct_answer_str}'. Sourced from verified MMLU (Machine Learning Benchmark).",
            "source": "Curated",
        })
        ml_count += 1
    logger.info("AIML questions collected: %d", ml_count)

    # ──────────────────────────────────────────────────────────────────────────
    # 2. DataScience (50 from cais/mmlu econometrics)
    # ──────────────────────────────────────────────────────────────────────────
    logger.info("Fetching 50 questions for DataScience from cais/mmlu (econometrics)...")
    ds_ds = load_dataset("cais/mmlu", "econometrics", split="test")
    ds_count = 0
    for row in ds_ds:
        if ds_count >= 50:
            break
        q_text = row["question"].strip()
        choices = [str(c).strip() for c in row["choices"]]
        answer_idx = int(row["answer"])
        if len(choices) != 4 or answer_idx < 0 or answer_idx > 3:
            continue

        q_type = "code" if ("```" in q_text or "SELECT " in q_text or "df[" in q_text) else "theory"
        correct_answer_str = choices[answer_idx]

        all_new_questions.append({
            "domain": "DataScience",
            "question_type": q_type,
            "sub_topic": "Statistics, Econometrics & Data Analysis",
            "difficulty": "medium",
            "question_text": q_text,
            "options": choices,
            "correct_option_index": answer_idx,
            "explanation": f"The correct answer is: '{correct_answer_str}'. Sourced from verified MMLU (Econometrics & Statistics Benchmark).",
            "source": "Curated",
        })
        ds_count += 1
    logger.info("DataScience questions collected: %d", ds_count)

    # ──────────────────────────────────────────────────────────────────────────
    # 3. SoftwareEngineering (50 from cais/mmlu college_computer_science)
    # ──────────────────────────────────────────────────────────────────────────
    logger.info("Fetching 50 questions for SoftwareEngineering from cais/mmlu (college_computer_science)...")
    ds_cs = load_dataset("cais/mmlu", "college_computer_science", split="test")
    cs_count = 0
    for row in ds_cs:
        if cs_count >= 50:
            break
        q_text = row["question"].strip()
        choices = [str(c).strip() for c in row["choices"]]
        answer_idx = int(row["answer"])
        if len(choices) != 4 or answer_idx < 0 or answer_idx > 3:
            continue

        q_type = "code" if ("```" in q_text or "def " in q_text or "{" in q_text or "for (" in q_text) else "theory"
        correct_answer_str = choices[answer_idx]

        all_new_questions.append({
            "domain": "SoftwareEngineering",
            "question_type": q_type,
            "sub_topic": "Computer Science & Software Architecture",
            "difficulty": "medium",
            "question_text": q_text,
            "options": choices,
            "correct_option_index": answer_idx,
            "explanation": f"The correct answer is: '{correct_answer_str}'. Sourced from verified MMLU (College Computer Science Benchmark).",
            "source": "Curated",
        })
        cs_count += 1
    logger.info("SoftwareEngineering questions collected: %d", cs_count)

    # ──────────────────────────────────────────────────────────────────────────
    # 4. CyberSecurity (50 from cais/mmlu computer_security)
    # ──────────────────────────────────────────────────────────────────────────
    logger.info("Fetching 50 questions for CyberSecurity from cais/mmlu (computer_security)...")
    ds_sec = load_dataset("cais/mmlu", "computer_security", split="test")
    sec_count = 0
    for row in ds_sec:
        if sec_count >= 50:
            break
        q_text = row["question"].strip()
        choices = [str(c).strip() for c in row["choices"]]
        answer_idx = int(row["answer"])
        if len(choices) != 4 or answer_idx < 0 or answer_idx > 3:
            continue

        q_type = "code" if ("```" in q_text or "def " in q_text or "AES" in q_text) else "theory"
        correct_answer_str = choices[answer_idx]

        all_new_questions.append({
            "domain": "CyberSecurity",
            "question_type": q_type,
            "sub_topic": "Computer Security & Cryptography",
            "difficulty": "medium",
            "question_text": q_text,
            "options": choices,
            "correct_option_index": answer_idx,
            "explanation": f"The correct answer is: '{correct_answer_str}'. Sourced from verified MMLU (Computer Security Benchmark).",
            "source": "Curated",
        })
        sec_count += 1
    logger.info("CyberSecurity questions collected: %d", sec_count)

    # ──────────────────────────────────────────────────────────────────────────
    # 5. Aptitude (50 Python Output Prediction MCQs from google-research-datasets/mbpp)
    # ──────────────────────────────────────────────────────────────────────────
    logger.info("Fetching 50 Python Output Prediction questions from MBPP (google-research-datasets/mbpp)...")
    ds_mbpp = load_dataset("google-research-datasets/mbpp", "sanitized", split="test")
    mbpp_count = 0

    for row in ds_mbpp:
        if mbpp_count >= 50:
            break
        task_id = row.get("task_id", mbpp_count)
        code = row["code"].strip()
        test_list = row.get("test_list", [])
        if not test_list:
            continue

        test_str = test_list[0].strip()
        match = re.search(r"assert\s+(.+?)\s*==\s*(.+)", test_str)
        if not match:
            continue

        call_expr = match.group(1).strip()
        expected_raw = match.group(2).strip()

        # Format clean markdown code snippet
        question_text = (
            f"What does the following Python snippet print?\n\n"
            f"```python\n"
            f"{code}\n\n"
            f"print({call_expr})\n"
            f"```"
        )

        distractors = generate_mbpp_distractors(expected_raw)
        if len(distractors) < 3:
            continue

        # Shuffle choices and find correct index
        choices = [expected_raw] + distractors[:3]
        random.seed(task_id)  # Deterministic shuffle per task
        random.shuffle(choices)
        correct_idx = choices.index(expected_raw)

        all_new_questions.append({
            "domain": "Aptitude",
            "question_type": "code",
            "sub_topic": "Python Code Execution & Logic",
            "difficulty": "medium",
            "question_text": question_text,
            "options": choices,
            "correct_option_index": correct_idx,
            "explanation": f"Executing the function with `{call_expr}` evaluates to `{expected_raw}`. Sourced from Google Research MBPP (Task #{task_id}).",
            "source": "Curated",
        })
        mbpp_count += 1
    logger.info("Aptitude (MBPP) questions collected: %d", mbpp_count)

    return all_new_questions


def ingest_to_sqlite(questions: list[dict]):
    """Ingest new questions into mcq_service.db safely without deleting existing ones."""
    db_path = Path(__file__).parent.parent / "mcq_service.db"
    db_url = f"sqlite:///{db_path}"
    engine = create_engine(db_url)
    Session = sessionmaker(bind=engine)
    session = Session()

    # Get existing question texts for deduplication
    existing_texts = set(session.scalars(select(Question.question_text)).all())
    logger.info("Existing questions in DB before ingestion: %d", len(existing_texts))

    inserted = 0
    skipped = 0

    for q in questions:
        if q["question_text"] in existing_texts:
            skipped += 1
            continue

        new_q = Question(
            domain=q["domain"],
            question_type=q.get("question_type", "theory"),
            sub_topic=q["sub_topic"],
            difficulty=q["difficulty"],
            question_text=q["question_text"],
            options=q["options"],
            correct_option_index=q["correct_option_index"],
            explanation=q["explanation"],
            source=q.get("source", "Curated"),
        )
        session.add(new_q)
        existing_texts.add(q["question_text"])
        inserted += 1

    session.commit()
    logger.info("Ingestion completed: %d newly inserted, %d skipped duplicates.", inserted, skipped)

    total_count = session.scalar(select(func.count()).select_from(Question))
    print(f"\n========================================================")
    print(f"🎉 TOTAL QUESTIONS IN DATABASE (OLD + NEW): {total_count}")
    print(f"========================================================\n")

    # Domain breakdown
    breakdown = session.execute(
        select(Question.domain, Question.question_type, func.count())
        .group_by(Question.domain, Question.question_type)
    ).all()
    print("Database Breakdown by Domain & Type:")
    for d, qt, count in breakdown:
        print(f"  - {d:20s} [{qt:7s}]: {count} questions")

    session.close()
    return total_count


if __name__ == "__main__":
    questions = fetch_and_build_questions()
    logger.info("Total fetched questions prepared: %d", len(questions))

    # Save to a json cache file for updating seed_data.py
    cache_file = Path(__file__).parent.parent / "hf_ingested_questions.json"
    with open(cache_file, "w", encoding="utf-8") as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    logger.info("Saved cache to %s", cache_file)

    ingest_to_sqlite(questions)
