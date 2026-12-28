import platform, subprocess, sys
from datetime import date
from config import *

def command(cmd):
    try:
        return subprocess.check_output(cmd, text=True, stderr=subprocess.STDOUT).strip()
    except Exception as e:
        return f"Could not run {' '.join(cmd)}: {e}"

def main():
    ollama_version = command(["ollama", "--version"])
    ollama_list = command(["ollama", "list"])
    text = f"""Serial: {SERIAL}
Student ID: {STUDENT_ID}
Name: {STUDENT_NAME}
Task: {TASK}
Model: {MODEL}
Block: {BLOCK}
Date of runs: [fill actual date range]
Output of `ollama list`:
{ollama_list}
Ollama version:
{ollama_version}
Python version: {sys.version}
Operating system: {platform.platform()}
Hardware: [fill CPU/GPU details]
RAM: [fill GB]
Where you ran it: Own computer
Total time taken for all runs: [fill actual elapsed time]
Anything unusual that happened: [fill, or write None]
"""
    ENVIRONMENT_TXT.write_text(text, encoding="utf-8")
    print(f"Wrote {ENVIRONMENT_TXT}. Edit hardware, RAM, dates and runtime fields.")
if __name__ == "__main__":
    main()
