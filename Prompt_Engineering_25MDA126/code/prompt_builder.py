from config import *

ROLE = "You are a careful reading-comprehension examiner."
MISMATCH_ROLE = "You are an experienced chef."
STEP_SENTENCE = "Think step by step, then give your final answer in the format above."

def build_prompt(q, style):
    task_text = (
        "Read the passage and answer the question. Use only the passage.\n\n"
        f"Passage:\n{q['context']}\n\n"
        f"Question: {q['question']}"
    )
    format_line = (
        "If the answer is not in the passage, reply exactly:\n"
        "Answer: Not found\n\n"
        "Otherwise give the shortest possible answer in this format:\n"
        "Answer: <short text>"
    )
    if style == "plain":
        parts = [task_text, format_line]
    elif style == "step":
        parts = [task_text, format_line, STEP_SENTENCE]
    elif style == "role":
        parts = [ROLE, task_text, format_line, STEP_SENTENCE]
    elif style == "mismatch":
        parts = [MISMATCH_ROLE, task_text, format_line, STEP_SENTENCE]
    else:
        raise ValueError(f"Unknown prompt style: {style}")
    return "\n\n".join(parts)
