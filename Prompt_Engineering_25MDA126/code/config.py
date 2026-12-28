from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE_DIR = ROOT / "code"
RESULTS_DIR = ROOT / "results"
DATA_DIR = ROOT / "data"
RESULTS_CSV = RESULTS_DIR / "results.csv"
QUESTIONS_JSON = DATA_DIR / "selected_questions.json"
ENVIRONMENT_TXT = ROOT / "environment.txt"
REPORT_PDF = ROOT / "report.pdf"
ANALYSIS_JSON = RESULTS_DIR / "analysis.json"

STUDENT_ID = "25MDA126"
STUDENT_NAME = "Seshabattar Venkata Seetaramappa Sudarshan"
SERIAL = 75  # inferred from allocation tuple; verify against official student_assignments.csv
TASK = "squad2"
MODEL = "llama3.2:3b"
BLOCK = 3

DATASET_NAME = "rajpurkar/squad_v2"
DATASET_SPLIT = "validation"
SELECTION_SEED = 2026

PROMPT_STYLES = ["plain", "step", "role", "mismatch"]
TEMPERATURES = [0.0, 0.3, 0.7, 1.0]
REPEATS = [1, 2, 3]
SEEDS = {1: 101, 2: 102, 3: 103}

NUM_CTX = 4096
NUM_PREDICT = 512
OLLAMA_URL = "http://localhost:11434/api/generate"
REQUEST_TIMEOUT_SECONDS = 600

CSV_COLUMNS = [
    "serial", "task", "model", "block", "prompt_style", "temperature",
    "repeat", "seed", "question_id", "is_anchor", "raw_output",
    "extracted_answer", "score", "numbers_check"
]
