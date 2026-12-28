import json, random, sys
from datasets import load_dataset
from config import *

def main():
    print("Loading squad_v2 validation...")
    dataset = load_dataset(DATASET_NAME, split=DATASET_SPLIT)
    idx = list(range(len(dataset)))
    random.Random(SELECTION_SEED).shuffle(idx)

    anchor = idx[:10]
    block_ids = idx[10 + 20 * BLOCK : 30 + 20 * BLOCK]
    selected = []
    for pos, question_id in enumerate(anchor + block_ids):
        row = dataset[question_id]
        selected.append({
            "question_id": int(question_id),
            "is_anchor": 1 if pos < 10 else 0,
            "id": row["id"],
            "title": row.get("title", ""),
            "context": row["context"],
            "question": row["question"],
            "answers": row["answers"],
        })

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with QUESTIONS_JSON.open("w", encoding="utf-8") as f:
        json.dump(selected, f, ensure_ascii=False, indent=2)

    print(f"Dataset rows: {len(dataset)}")
    print("Anchor IDs:", anchor)
    print("First 3 Block 3 IDs:", block_ids[:3])
    print("All 20 Block IDs:", block_ids)
    print(f"Saved {len(selected)} questions to {QUESTIONS_JSON}")
    print("CHECK these IDs against the official class list before running the experiment.")

if __name__ == "__main__":
    main()
