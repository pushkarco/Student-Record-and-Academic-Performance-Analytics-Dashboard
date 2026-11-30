# Data Visualization Report

The project uses Matplotlib and Seaborn to create all visualizations.

| Visualization | Analytical use |
|---|---|
| Bar chart | Compare subject average marks |
| Pie chart | Show grade distribution share |
| Line graph | Compare average marks across semesters |
| Histogram | Show marks frequency distribution |
| Box plot | Compare subject marks spread and outliers |
| Heatmap | Show correlations among marks, attendance, semester and session counts |
| Count plot | Show subject-record counts by grade |

Charts are implemented in `src/visualizations.py` and displayed in the Streamlit dashboard. Static PNG exports of the seven chart types are included in the downloadable project package. The dashboard also renders them dynamically from selected data and filters.
