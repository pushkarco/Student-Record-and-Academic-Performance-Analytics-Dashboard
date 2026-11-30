"""Generate the cleaned dataset from the supplied raw CSV."""
from pathlib import Path
import json
from src.data_loader import load_dataset, clean_dataset

ROOT = Path(__file__).resolve().parents[1]
raw = ROOT / "data" / "raw" / "student_dataset.csv"
out = ROOT / "data" / "processed" / "cleaned_dataset.csv"
report = ROOT / "docs" / "cleaning_metrics.json"
frame = load_dataset(raw)
cleaned, metrics = clean_dataset(frame)
out.parent.mkdir(parents=True, exist_ok=True)
cleaned.to_csv(out, index=False)
report.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
print(json.dumps(metrics, indent=2))
print(f"Cleaned dataset saved to: {out}")
