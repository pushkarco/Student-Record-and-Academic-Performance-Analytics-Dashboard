"""Export Matplotlib and Seaborn charts as static PNG files."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from src.visualizations import (subject_bar,grade_pie,semester_line,marks_histogram,subject_box,correlation_heatmap,grade_countplot,attendance_comparison)

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/"data"/"processed"/"cleaned_dataset.csv"
OUTPUT=ROOT/"reports"/"charts"

def main():
    if not DATA.exists():
        raise FileNotFoundError(f"Cleaned dataset not found: {DATA}. Run scripts.prepare_data first.")
    frame=pd.read_csv(DATA)
    OUTPUT.mkdir(parents=True,exist_ok=True)
    charts={
        "subject_average_bar.png":subject_bar,
        "grade_distribution_pie.png":grade_pie,
        "semester_trend_line.png":semester_line,
        "marks_histogram.png":marks_histogram,
        "subject_marks_boxplot.png":subject_box,
        "academic_correlation_heatmap.png":correlation_heatmap,
        "grade_countplot.png":grade_countplot,
        "attendance_comparison_by_course.png":attendance_comparison,
    }
    for filename,make_chart in charts.items():
        figure=make_chart(frame)
        figure.savefig(OUTPUT/filename,dpi=160,bbox_inches="tight")
        plt.close(figure)
        print(f"Saved: {OUTPUT/filename}")

if __name__=="__main__":
    main()
