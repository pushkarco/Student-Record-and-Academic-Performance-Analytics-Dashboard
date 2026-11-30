"""Dataset import, validation and cleaning using Pandas."""
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = [
    "student_id", "student_name", "course", "semester", "subject", "marks",
    "classes_attended", "total_classes", "attendance_pct"
]


def load_dataset(path: str | Path) -> pd.DataFrame:
    """Load a CSV file and verify required columns are present."""
    frame = pd.read_csv(path)
    missing = [column for column in REQUIRED_COLUMNS if column not in frame.columns]
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing)}")
    return frame


def clean_dataset(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean duplicates, types, invalid values and missing fields."""
    data = frame.copy()
    initial_rows = len(data)
    data.columns = [str(column).strip().lower() for column in data.columns]
    missing_columns = [c for c in REQUIRED_COLUMNS if c not in data.columns]
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing_columns)}")
    duplicate_count = int(data.duplicated().sum())
    data = data.drop_duplicates().copy()
    for column in ["student_id", "student_name", "course", "subject"]:
        data[column] = data[column].astype("string").str.strip()
    for column in ["semester", "marks", "classes_attended", "total_classes", "attendance_pct"]:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    invalid_marks = int(((data["marks"] < 0) | (data["marks"] > 100)).sum())
    data.loc[(data["marks"] < 0) | (data["marks"] > 100), "marks"] = pd.NA
    invalid_attendance = int(((data["classes_attended"] < 0) |
                              (data["total_classes"] < 0) |
                              (data["classes_attended"] > data["total_classes"])).sum())
    invalid_sessions = ((data["classes_attended"] < 0) | (data["total_classes"] < 0) |
                        (data["classes_attended"] > data["total_classes"]))
    data.loc[invalid_sessions, ["classes_attended", "total_classes"]] = pd.NA
    data.loc[(data["attendance_pct"] < 0) | (data["attendance_pct"] > 100), "attendance_pct"] = pd.NA

    identity_cols = ["student_id", "student_name", "course", "semester", "subject"]
    missing_identity = int(data[identity_cols].isna().any(axis=1).sum())
    data = data.dropna(subset=identity_cols).copy()

    before_attendance_missing = int(data["attendance_pct"].isna().sum())
    can_calculate = data["total_classes"].gt(0) & data["classes_attended"].notna() & data["total_classes"].notna()
    calculated = data["classes_attended"] / data["total_classes"] * 100
    data.loc[data["attendance_pct"].isna() & can_calculate, "attendance_pct"] = calculated
    attendance_fill = float(data["attendance_pct"].median()) if data["attendance_pct"].notna().any() else 0.0
    remaining_attendance = int(data["attendance_pct"].isna().sum())
    data["attendance_pct"] = data["attendance_pct"].fillna(attendance_fill).clip(0, 100)
    data["total_classes"] = data["total_classes"].fillna(100).astype(int)
    data["classes_attended"] = data["classes_attended"].fillna(
        (data["attendance_pct"] / 100 * data["total_classes"]).round()
    ).astype(int)
    data["classes_attended"] = data[["classes_attended", "total_classes"]].min(axis=1).astype(int)

    before_marks_missing = int(data["marks"].isna().sum())
    global_mark_median = float(data["marks"].median()) if data["marks"].notna().any() else 0.0
    subject_medians = data.groupby("subject")["marks"].transform("median")
    data["marks"] = data["marks"].fillna(subject_medians).fillna(global_mark_median).clip(0, 100)
    data["marks"] = data["marks"].round(2)
    data["attendance_pct"] = data["attendance_pct"].round(2)
    data["semester"] = data["semester"].astype(int)
    data["grade"] = data["marks"].map(
        lambda value: "A+" if value >= 90 else "A" if value >= 80 else
        "B" if value >= 70 else "C" if value >= 60 else
        "D" if value >= 50 else "F"
    ).astype("string")
    data = data.sort_values(["student_id", "semester", "subject"]).reset_index(drop=True)

    report = {
        "initial_rows": initial_rows,
        "duplicate_rows_removed": duplicate_count,
        "invalid_marks_set_missing": invalid_marks,
        "missing_marks_imputed": before_marks_missing,
        "invalid_attendance_records": invalid_attendance,
        "missing_attendance_pct_before_recalculation": before_attendance_missing,
        "attendance_values_imputed_after_recalculation": remaining_attendance,
        "records_missing_identity_removed": missing_identity,
        "final_rows": len(data),
        "final_missing_values": int(data.isna().sum().sum()),
    }
    return data, report
