import argparse, csv, json, time
from pathlib import Path
from tqdm import tqdm
from config import *
from prompt_builder import build_prompt
from scoring import extract_answer, score_squad
from ollama_client import generate

def load_questions():
    if not QUESTIONS_JSON.exists():
        raise FileNotFoundError("Run `python code/prepare.py` first.")
    return json.loads(QUESTIONS_JSON.read_text(encoding="utf-8"))

def completed_keys(path):
    done = set()
    if path.exists():
        with path.open(newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                done.add((row["prompt_style"], float(row["temperature"]),
                          int(row["repeat"]), int(row["question_id"])))
    return done

def run(limit=None):
    questions = load_questions()
    if limit is not None:
        questions = questions[:limit]
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    exists = RESULTS_CSV.exists() and RESULTS_CSV.stat().st_size > 0
    done = completed_keys(RESULTS_CSV)

    total = len(questions) * len(PROMPT_STYLES) * len(TEMPERATURES) * len(REPEATS)
    started = time.time()
    new_count = 0

    with RESULTS_CSV.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_COLUMNS)
        if not exists:
            writer.writeheader()
            f.flush()

        jobs = [(q, style, temp, rep)
                for q in questions
                for style in PROMPT_STYLES
                for temp in TEMPERATURES
                for rep in REPEATS]
        for q, style, temp, rep in tqdm(jobs, desc="Ollama runs"):
            key = (style, float(temp), int(rep), int(q["question_id"]))
            if key in done:
                continue
            prompt = build_prompt(q, style)
            raw, meta = generate(prompt, temp, SEEDS[rep])
            extracted = extract_answer(raw)
            score = score_squad(extracted, q["answers"])
            row = {
                "serial": SERIAL, "task": TASK, "model": MODEL, "block": BLOCK,
                "prompt_style": style, "temperature": temp, "repeat": rep,
                "seed": SEEDS[rep], "question_id": q["question_id"],
                "is_anchor": q["is_anchor"], "raw_output": raw,
                "extracted_answer": extracted, "score": score, "numbers_check": ""
            }
            writer.writerow(row)
            f.flush()
            new_count += 1

    elapsed = time.time() - started
    print(f"New runs written: {new_count}")
    print(f"Elapsed this session: {elapsed/60:.1f} minutes")
    print(f"CSV: {RESULTS_CSV}")
    print("Note: a --limit 5 pilot produces 240 runs; move/clear that pilot CSV before the full 1,440-run submission.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=None,
                        help="Run only the first N selected questions (pilot).")
    args = parser.parse_args()
    run(args.limit)
