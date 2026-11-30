# Student Record and Academic Performance Analytics Dashboard

A complete Python student and academic record management system extended with a data analytics dashboard. It uses object-oriented programming, CSV persistence, NumPy, Pandas, Matplotlib, Seaborn and Streamlit.

> **Dataset notice:** All bundled student data are synthetic demonstration data. They are not real institutional student records.

## Features

### Student and Academic Record Management
- Add, search, update and delete student records.
- Maintain a subject catalogue.
- Add, update and delete subject marks by student and semester.
- Record and update attended/total class counts; attendance percentage is calculated automatically.
- Generate downloadable student academic reports.
- Persist student, subject, marks and attendance data in CSV files.

### Analytics Dashboard
- Total students, class average, highest overall scorer, average attendance and best-performing semester.
- Distinct-student ranking across semesters and a separate student-semester ranking.
- Academic support identification using documented thresholds.
- Course, semester and subject filters; CSV upload for analysis.
- Grade distribution, subject averages, attendance distribution and semester trends.
- Eight charts, including all seven chart types named in the assignment and an attendance comparison chart.
- Download filtered data and a summary report.

## Project Structure

```text
├── app.py
├── requirements.txt
├── run_dashboard.bat
├── data/
│   ├── raw/student_dataset.csv
│   ├── processed/cleaned_dataset.csv
│   └── managed/
│       ├── student_master.csv
│       ├── subject_catalog.csv
│       └── academic_records.csv
├── notebooks/
│   ├── NumPy_Analysis.ipynb
│   └── Pandas_Analysis.ipynb
├── src/
│   ├── data_loader.py
│   ├── analytics.py
│   ├── visualizations.py
│   └── student_system.py
├── scripts/
│   ├── prepare_data.py
│   └── export_charts.py
├── reports/charts/
├── docs/
└── tests/
```

## Setup

Python 3.10 or later. Open a terminal at the project root.

```bash
python -m pip install -r requirements.txt
```

## Prepare / Rebuild the Cleaned Dataset

```bash
python -m scripts.prepare_data
```

## Run the Dashboard

```bash
python -m streamlit run app.py
```

On Windows, `run_dashboard.bat` installs requirements, prepares data and starts Streamlit.

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Regenerate Static Chart Images

```bash
python -m scripts.export_charts
```

The export script generates eight PNG charts in `reports/charts/`. The prepared submission ZIP also includes the generated chart images. A fresh Git checkout can regenerate them with the command above.

## Run the Analysis Notebooks

Open `notebooks/NumPy_Analysis.ipynb` and `notebooks/Pandas_Analysis.ipynb` in Jupyter or VS Code and run the cells from top to bottom.

## Data Model and Cleaning Rules

Each academic row represents one student's result for one subject in one semester. Exact duplicate rows are removed. Marks outside 0–100 are treated as missing and imputed using the subject median, then the global median as fallback. Missing attendance percentages are calculated from attended/total classes where possible, then remaining gaps are filled using the median. Rows missing student identity, course, semester or subject are removed. Grades are recalculated after cleaning.

The grade scale is A+ (90–100), A (80–89.99), B (70–79.99), C (60–69.99), D (50–59.99), F (below 50). The assignment does not specify official grade boundaries, so this is a documented implementation assumption.

A student-semester result is flagged for academic support when its average marks are below 50% **or** average attendance is below 75%. The dashboard KPI counts distinct students; the support table shows the semester-level records.

## Final Project Presentation

The complete 15-slide, GitHub-renderable presentation is included at `presentation/Final_Project_Presentation.md`. Presenter cues and the suggested live demo are in `docs/Final_Project_Presentation_Notes.md`.

## Final Project Presentation

The complete slide-by-slide presentation is available at `presentation/Final_Project_Presentation.md`. Presenter cues and the suggested live demo are in `docs/Final_Project_Presentation_Notes.md`.

## Documentation

The `docs/` folder includes problem understanding, dataset description, algorithm design, flowcharts, pseudocode, analysis methodology, NumPy and Pandas implementation notes, student-system integration design, data cleaning report, EDA report, visualization report, dashboard guide, testing report, technical documentation, user manual and future enhancement plan.

## Privacy

The repository contains only synthetic sample data. Do not commit real student names, roll numbers, marks, attendance or other personally identifiable institutional records to a public repository.
