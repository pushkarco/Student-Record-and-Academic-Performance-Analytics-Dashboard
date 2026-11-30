# Data Visualization Report

The project uses Matplotlib and Seaborn. All seven chart types named in the assignment are implemented and exported as PNG files in `reports/charts/`; the Streamlit dashboard also regenerates them dynamically from the active filters.

| Chart | File | Analytical use |
|---|---|---|
| Bar chart | `subject_average_bar.png` | Compare average marks by subject |
| Pie chart | `grade_distribution_pie.png` | Show grade distribution share |
| Line graph | `semester_trend_line.png` | Compare average marks across semesters |
| Histogram | `marks_histogram.png` | Show marks frequency distribution |
| Box plot | `subject_marks_boxplot.png` | Compare subject marks spread and outliers |
| Heatmap | `academic_correlation_heatmap.png` | Show correlations among marks, attendance, semester and session counts |
| Count plot | `grade_countplot.png` | Show subject-record counts by grade |
| Attendance comparison | `attendance_comparison_by_course.png` | Compare average attendance by course against a 75% reference line |

The dashboard displays all eight charts. The additional attendance-comparison chart directly addresses the assignment's request to visualize attendance comparison.
