"""NumPy and Pandas analysis functions for academic performance."""
import numpy as np
import pandas as pd


def calculate_grade(value: float) -> str:
    value = float(value)
    if not 0 <= value <= 100:
        raise ValueError("Marks must be between 0 and 100.")
    if value >= 90: return "A+"
    if value >= 80: return "A"
    if value >= 70: return "B"
    if value >= 60: return "C"
    if value >= 50: return "D"
    return "F"


def numpy_statistics(series: pd.Series) -> dict:
    values = pd.to_numeric(series, errors="coerce").dropna().to_numpy(dtype=float)
    if values.size == 0:
        return {"count": 0, "mean": np.nan, "median": np.nan, "maximum": np.nan,
                "minimum": np.nan, "std_dev": np.nan}
    return {
        "count": int(values.size), "mean": float(np.mean(values)),
        "median": float(np.median(values)), "maximum": float(np.max(values)),
        "minimum": float(np.min(values)), "std_dev": float(np.std(values)),
    }


def student_performance(frame: pd.DataFrame) -> pd.DataFrame:
    """Rank student-semester results."""
    return (frame.groupby(["student_id", "student_name", "course", "semester"], as_index=False)
            .agg(average_marks=("marks", "mean"), attendance_pct=("attendance_pct", "mean"))
            .assign(grade=lambda d: d["average_marks"].map(calculate_grade))
            .sort_values("average_marks", ascending=False))


def overall_student_performance(frame: pd.DataFrame) -> pd.DataFrame:
    """Rank distinct students across all selected semesters."""
    return (frame.groupby(["student_id", "student_name", "course"], as_index=False)
            .agg(average_marks=("marks", "mean"), attendance_pct=("attendance_pct", "mean"))
            .assign(grade=lambda d: d["average_marks"].map(calculate_grade))
            .sort_values("average_marks", ascending=False))


def subject_performance(frame: pd.DataFrame) -> pd.DataFrame:
    return (frame.groupby("subject", as_index=False)
            .agg(average_marks=("marks", "mean"), median_marks=("marks", "median"),
                 student_subject_records=("marks", "count"))
            .sort_values("average_marks", ascending=False))


def grade_distribution(frame: pd.DataFrame) -> pd.DataFrame:
    counts = frame["grade"].value_counts().reindex(["A+", "A", "B", "C", "D", "F"], fill_value=0)
    return counts.rename_axis("grade").reset_index(name="count")


def attendance_distribution(frame: pd.DataFrame) -> pd.DataFrame:
    bins = [-0.01, 59.99, 74.99, 89.99, 100.01]
    labels = ["Below 60%", "60–74%", "75–89%", "90–100%"]
    return (pd.cut(frame["attendance_pct"], bins=bins, labels=labels)
            .value_counts().reindex(labels, fill_value=0)
            .rename_axis("attendance_band").reset_index(name="records"))


def semester_performance(frame: pd.DataFrame) -> pd.DataFrame:
    return (frame.groupby("semester", as_index=False)
            .agg(average_marks=("marks", "mean"), average_attendance=("attendance_pct", "mean"))
            .sort_values("semester"))


def academic_support_students(frame: pd.DataFrame, marks_threshold=50, attendance_threshold=75) -> pd.DataFrame:
    perf = student_performance(frame)
    return perf[(perf["average_marks"] < marks_threshold) |
                (perf["attendance_pct"] < attendance_threshold)].sort_values("average_marks")


def dashboard_summary(frame: pd.DataFrame) -> dict:
    """Summarize class KPIs and rank the highest overall student."""
    student_avgs = overall_student_performance(frame)
    stats = numpy_statistics(frame["marks"])
    attendance_stats = numpy_statistics(frame["attendance_pct"])
    semester_stats = semester_performance(frame)
    top = student_avgs.iloc[0] if not student_avgs.empty else None
    best_semester = (semester_stats.sort_values("average_marks", ascending=False).iloc[0]
                     if not semester_stats.empty else None)
    return {
        "total_students": int(frame["student_id"].nunique()),
        "average_marks": stats["mean"],
        "highest_scorer": str(top["student_name"]) if top is not None else "—",
        "highest_scorer_average": float(top["average_marks"]) if top is not None else np.nan,
        "average_attendance": attendance_stats["mean"],
        "best_semester": int(best_semester["semester"]) if best_semester is not None else 0,
        "best_semester_average": float(best_semester["average_marks"]) if best_semester is not None else np.nan,
        "support_students": int(academic_support_students(frame)["student_id"].nunique()),
    }
