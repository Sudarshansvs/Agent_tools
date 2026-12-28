import zipfile, csv
from config import *

def main():
    if not RESULTS_CSV.exists():
        raise FileNotFoundError("results.csv missing")
    with RESULTS_CSV.open(newline="", encoding="utf-8") as f:
        rows = sum(1 for _ in csv.DictReader(f))
    if rows != 1440:
        raise SystemExit(f"Refusing final package: results.csv has {rows} rows, expected 1440.")
    for p in [REPORT_PDF, ENVIRONMENT_TXT]:
        if not p.exists():
            raise FileNotFoundError(f"Required file missing: {p}")
    folder = "75_SeshabattarVenkataSeetaramappaSudarshan"
    zip_path = ROOT.parent / f"{folder}.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(RESULTS_CSV, f"{folder}/results.csv")
        z.write(REPORT_PDF, f"{folder}/report.pdf")
        z.write(ENVIRONMENT_TXT, f"{folder}/environment.txt")
        for p in CODE_DIR.glob("*.py"):
            z.write(p, f"{folder}/code/{p.name}")
    print(zip_path)
if __name__ == "__main__":
    main()
