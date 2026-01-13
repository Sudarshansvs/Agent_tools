import csv
import os
from typing import Dict
from models import ResumeRecord

DATA_DIR = "data"
CSV_PATH = os.path.join(DATA_DIR, "resumes.csv")

# In-memory store
memory_store: Dict[str, ResumeRecord] = {}

def init_csv():
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(CSV_PATH):
        with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "resume_id",
                "user_id",
                "job_description",
                "original_resume",
                "optimized_resume",
                "match_score"
            ])

def save_to_csv(record: ResumeRecord):
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(record.model_dump().values())

def read_all_from_csv():
    records = []
    with open(CSV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            records.append(row)
    return records
