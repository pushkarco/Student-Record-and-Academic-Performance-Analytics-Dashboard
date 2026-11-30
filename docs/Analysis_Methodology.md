# Analysis Methodology

1. **Import:** read the raw CSV using Pandas and validate required columns.
2. **Inspect:** examine data types, row counts, missing values and duplicate rows.
3. **Clean:** remove exact duplicates; convert numeric values; invalidate impossible marks/attendance; recalculate attendance percentages where possible; impute remaining missing marks using subject medians; remove rows missing key identity fields.
4. **Transform:** recalculate grades with documented thresholds.
5. **Analyse:** use NumPy for descriptive statistics and Pandas for grouping, sorting, filtering and aggregation.
6. **Explore:** calculate student-semester averages, subject averages, grade and attendance distributions, toppers, support candidates and semester trends.
7. **Visualize:** render bar, pie, line, histogram, box, heatmap and count plots using Matplotlib and Seaborn.
8. **Present:** use Streamlit KPIs, filters, charts, tables and downloadable outputs.

## Definitions
- Student average: mean of that student's subject marks within a semester.
- Class average: mean of all cleaned subject marks in the selected dataset.
- Subject average: mean marks across records for a subject.
- Highest scorer: student-semester record with the highest student average.
- Best semester: semester with the highest mean marks.
- Grade distribution: counts of cleaned student-subject marks by grade.
- Academic support: student-semester average below 50% or attendance below 75%.
