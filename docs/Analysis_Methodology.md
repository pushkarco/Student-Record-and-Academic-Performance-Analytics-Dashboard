# Analysis Methodology

1. **Revisit the record system:** identify student, course, subject, examination-mark and attendance records from the earlier student management system.
2. **Import:** read a CSV dataset using Pandas and validate the required columns.
3. **Inspect:** examine data types, row counts, missing values and duplicate rows.
4. **Clean:** remove exact duplicates; convert numeric fields; invalidate impossible marks and attendance; calculate missing attendance percentages from session counts where possible; impute remaining missing marks using subject medians; remove rows missing key identity fields.
5. **Transform:** recalculate grades using the documented grade boundaries.
6. **Analyse:** use NumPy for numerical statistics and Pandas for grouping, sorting, filtering and aggregation.
7. **Explore:** calculate student-wide and student-semester averages, subject averages, grade and attendance distributions, toppers, support candidates and semester trends.
8. **Visualize:** render bar, pie, line, histogram, box, heatmap, count and attendance-comparison charts using Matplotlib and Seaborn.
9. **Present:** use Streamlit KPIs, filters, charts, tables and downloadable outputs.

## Definitions
- **Class average:** mean of all cleaned student-subject marks in the selected dataset.
- **Overall student average:** mean of all selected subject marks for one student across selected semesters.
- **Student-semester average:** mean of that student's subject marks within one semester.
- **Highest overall scorer:** student with the highest overall student average.
- **Best semester:** semester with the highest class mean mark.
- **Subject average:** mean marks across all selected records for a subject.
- **Grade distribution:** counts of cleaned student-subject marks by grade.
- **Academic support:** student-semester average below 50% or average attendance below 75%.
