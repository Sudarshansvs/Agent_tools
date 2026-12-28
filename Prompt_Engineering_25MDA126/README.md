# Prompt Engineering Assignment — 25MDA126

Configured from the supplied allocation:
- Student ID: 25MDA126
- Numeric serial inferred from allocation tuple: 75 (verify against `student_assignments.csv`)
- Task: `squad2`
- Model: `llama3.2:3b`
- Block: `3`
- Dataset: `squad_v2`, `validation`

## Important
This project performs **real Ollama inference**. It does not contain fabricated results.
The complete 1,440-run experiment must be executed on a machine where Ollama is installed and
`llama3.2:3b` is available. Results are appended after every run and can be resumed.

## 1. Requirements

- Ollama >= 0.40.19
- Python 3.10+
- Model: `llama3.2:3b`
- Context window: 4096
- Internet access for the first Hugging Face dataset download

## 2. Setup (macOS)

```bash
ollama --version
ollama pull llama3.2:3b
ollama list

cd Prompt_Engineering_25MDA126
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 3. Verify assignment selection

```bash
python code/prepare.py
```

This prints the 10 anchor IDs and first 3 Block 3 IDs. Compare these with the official
class allocation/check table before running the experiment. Do not change the seed (2026),
dataset, split, or selection logic.

The numeric serial 75 is mathematically implied by `squad2`, `llama3.2:3b`, block 3
under the assignment's Section 2 mapping, but verify it against the official CSV.

## 4. Pilot: five questions

```bash
python code/run_experiment.py --limit 5
```

The five-question pilot runs all 4 prompt styles × 4 temperatures × 3 repeats = 240 runs.
It is useful for timing and validating output/scoring. It is **not** the final 1,440-run
submission by itself. After pilot validation, run the complete experiment using the same
`results/results.csv`; the runner will skip the 240 completed combinations and execute the
remaining combinations. The resulting CSV will then contain exactly 1,440 rows.
If you prefer to discard the pilot, back it up and remove `results/results.csv` before the
full run; the full run will then execute all 1,440 combinations from scratch.

## 5. Full experiment

```bash
python code/run_experiment.py
```

The runner writes one CSV row after every successful model call. If interrupted, rerun
the same command; completed combinations are skipped automatically.

Total: 30 questions × 4 prompt styles × 4 temperatures × 3 repeats = 1,440 rows.

## 6. Generate analysis and report

After all runs finish:

```bash
python code/analyze.py
```

This creates:
- `results/analysis.json`
- `report.pdf` (up to 3 pages)

Review the report's Q6 wrong-answer explanation and Q7 limitation/AI-use wording before
submission. The generated report intentionally labels interpretation text as a draft;
you must review it against the actual example and your own experience.

## 7. Environment record

Run:

```bash
python code/write_environment.py
```

Then edit `environment.txt` to fill in:
- exact Ollama version and `ollama list` output
- Python/library versions
- hardware/RAM/macOS version
- date range and total elapsed time
- anything unusual

## 8. Final packaging

Once the CSV has exactly 1,440 data rows, report is reviewed, and environment details are
complete:

```bash
python code/package_submission.py
```

It creates `75_SeshabattarVenkataSeetaramappaSudarshan.zip` with the required folder structure.

## Academic integrity and reproducibility

- Do not edit raw outputs or scores by hand.
- Do not rerun malformed outputs to improve them; the assignment says malformed output scores 0.
- Keep the raw CSV and code safe; the following mini-project uses these results.
- The code uses AI assistance for implementation. Disclose this in Q7 and ensure you can
  explain the code.
