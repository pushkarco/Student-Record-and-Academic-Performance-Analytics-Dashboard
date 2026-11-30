# Unit 5 Final Project Presentation
## Student Record and Academic Management System — Academic Performance Analytics Dashboard

**B.Tech · AI & Data Science · Academic Year 2026–27**

> **Dataset notice:** Every bundled student record is synthetic demonstration data. These are not real institutional records. The results below describe only this sample dataset.

---

## Slide 1 — From academic records to actionable insights

This project extends a student academic record system with a complete analytics workflow: data import, cleaning, statistical analysis, exploratory data analysis, visualization and an interactive Streamlit dashboard.

**Dataset at a glance:** 150 cleaned records · 10 synthetic students · 5 subjects · 3 semesters.

---

## Slide 2 — Why analyse student records?

A record system stores student details, marks and attendance. Analytics makes those records easier to compare and interpret.

The dashboard is designed to answer:
- What is the class average?
- Who has the highest overall average?
- Which subject performs best?
- Which students may need academic support?
- How are grades and attendance distributed?
- Which semester has the highest average marks?

---

## Slide 3 — Dataset overview

Each row represents one **student–subject–semester result**.

| Dimension | Fields |
|---|---|
| Identity | `student_id`, `student_name` |
| Grouping | `course`, `semester`, `subject` |
| Performance | `marks`, `grade` |
| Attendance | `classes_attended`, `total_classes`, `attendance_pct` |

The cleaned dataset contains 150 rows, 10 distinct student IDs, 5 subjects, 3 courses and 3 semesters. All fields are populated after cleaning.

---

## Slide 4 — Data cleaning

The cleaning process follows this sequence:

**Import → inspect → remove exact duplicates → validate numeric fields → repair missing values → recalculate grades → verify the cleaned dataset.**

| Cleaning metric | Result |
|---|---:|
| Initial rows | 152 |
| Duplicate rows removed | 2 |
| Invalid marks set to missing | 3 |
| Missing marks imputed | 7 |
| Missing attendance percentages before recalculation | 3 |
| Attendance percentages imputed after recalculation | 0 |
| Records missing identity removed | 0 |
| Final rows | 150 |
| Final missing values | 0 |

Marks are imputed using the subject median, with a global median fallback. Attendance percentages are recalculated from attended and total class counts where possible.

---

## Slide 5 — Methodology and technology

| Stage | Technology | Purpose |
|---|---|---|
| Import and clean | Pandas | Read CSV, inspect types, deduplicate, impute and validate |
| Numerical analysis | NumPy | Mean, median, minimum, maximum, standard deviation and attendance |
| Grouped analysis | Pandas | Filter, sort, group and aggregate by student, subject, course and semester |
| Visualization | Matplotlib and Seaborn | Required chart types plus attendance comparison |
| Presentation | Streamlit | Interactive filters, KPI cards, charts, tables and downloads |

**Definitions used:** overall student average combines selected subject marks across semesters; student–semester average calculates one student's result within one semester; best semester is the semester with the highest class mean mark.

---

## Slide 6 — Class snapshot

| Metric | Result |
|---|---:|
| Class average marks | **70.07%** |
| Median marks | **69.50%** |
| Population standard deviation | **13.29** |
| Average attendance | **79.00%** |
| Highest overall student average | **Student 07 — 86.73%** |
| Best semester | **Semester 3 — 72.66%** |

The academic-support rule flags student–semester records with average marks below 50% **or** average attendance below 75%. Under this rule, 6 distinct students appear across 7 student–semester records. This is a screening flag, not a diagnosis.

---

## Slide 7 — Semester trends

![Semester performance trend](../reports/charts/semester_trend_line.png)

| Semester | Average marks | Average attendance |
|---:|---:|---:|
| 1 | 67.25% | 77.20% |
| 2 | 70.29% | 80.80% |
| 3 | 72.66% | 79.00% |

Average marks increase across the three semesters. Attendance reaches its highest mean in Semester 2 and eases slightly in Semester 3.

---

## Slide 8 — Subject performance

![Subject averages](../reports/charts/subject_average_bar.png)

| Subject | Average marks |
|---|---:|
| Data Structures | **71.97%** |
| Mathematics | 70.87% |
| Python Programming | 70.67% |
| Physics | 68.90% |
| Chemistry | 67.93% |

Data Structures has the highest average and Chemistry the lowest. The difference is 4.04 percentage points.

---

## Slide 9 — Grade and attendance distributions

![Grade distribution](../reports/charts/grade_distribution_pie.png)

| Grade | Count |
|---|---:|
| A+ | 9 |
| A | 30 |
| B | 36 |
| C | 37 |
| D | 31 |
| F | 7 |

![Attendance comparison by course](../reports/charts/attendance_comparison_by_course.png)

Attendance bands across the 150 records: 60–74% = 58; 75–89% = 54; 90–100% = 38; below 60% = 0.

---

## Slide 10 — Additional visualization diagnostics

![Marks histogram](../reports/charts/marks_histogram.png)

![Subject marks box plot](../reports/charts/subject_marks_boxplot.png)

![Academic correlation heatmap](../reports/charts/academic_correlation_heatmap.png)

![Grade count plot](../reports/charts/grade_countplot.png)

The project implements all seven chart types named in the assignment: bar chart, pie chart, line graph, histogram, box plot, heatmap and count plot. The attendance-comparison chart is an additional visualization.

---

## Slide 11 — Dashboard experience

The Streamlit dashboard brings together:
- Course, semester and subject filters.
- KPI cards for student count, average marks, highest scorer and attendance.
- Subject, grade, attendance and semester visualizations.
- Overall student and student–semester rankings.
- Academic-support candidate table.
- Filtered data and summary report downloads.

The dashboard also contains student and academic-record management controls.

---

## Slide 12 — Student-system integration

The project combines student management with analytics.

**Student management:** add, search, update and delete student records; maintain a subject catalogue; record marks and attendance; generate student academic reports.

**Persistence:** managed student, subject and academic records are stored in CSV files.

**Analytics:** raw CSV data is cleaned into a processed dataset and analysed separately with NumPy and Pandas before being presented through the dashboard.

---

## Slide 13 — Testing and validation

The automated test suite was run from the repository root:

```bash
python -m unittest discover -s tests -v
```

**Result: 26 tests passed · 0 failures · 0 errors.**

Coverage includes:
- CSV import, duplicate handling, missing-value cleaning and grade recalculation.
- NumPy statistics and Pandas aggregation.
- Overall student ranking and student–semester ranking.
- Grade distribution, attendance distribution and academic-support logic.
- All chart types and attendance comparison rendering.
- Student, subject and academic-record operations, validation and report generation.

---

## Slide 14 — Findings and interpretation

1. **Semester 3 leads:** average marks are 72.66%, up 5.41 percentage points from Semester 1.
2. **Data Structures leads:** its 71.97% subject average is the highest among the five subjects.
3. **Attendance merits review:** overall average attendance is 79.00%, with 58 records in the 60–74% band.
4. **Support flags need context:** the rule identifies 6 distinct students across 7 student–semester records.

**Practical next steps:** review individual student–semester records, check attendance context, target subject-level revision support and compare trends over larger datasets and more semesters.

These findings are descriptive signals from a small synthetic sample, not conclusions about a real institution. Institutions should set and validate their own grade and support thresholds.

---

## Slide 15 — Conclusion and demonstration

The project demonstrates a working path from academic records to analysis:
1. Install the dependencies: `python -m pip install -r requirements.txt`.
2. Launch the dashboard: `python -m streamlit run app.py`.
3. Demonstrate filters, KPI cards, charts, rankings, support table and record-management controls.

**Limitations:** the bundled sample is synthetic and includes 10 students. Grade and academic-support thresholds are documented implementation assumptions.

**Repository:** [Student Record and Academic Performance Analytics Dashboard](https://github.com/pushkarco/Student-Record-and-Academic-Performance-Analytics-Dashboard)
