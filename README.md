# Student Record and Academic Performance Analytics Dashboard

A Python academic analytics project that imports student records, cleans and analyses marks and attendance, creates statistical summaries and visualizations, and presents results in an interactive Streamlit dashboard.

> **Dataset notice:** The included student dataset is synthetic demonstration data. It is not real institutional student information.

## Project Structure
```text
├── app.py
├── requirements.txt
├── run_dashboard.bat
├── data/
│   ├── raw/student_dataset.csv
│   └── processed/cleaned_dataset.csv
├── notebooks/
│   ├── NumPy_Analysis.ipynb
│   └── Pandas_Analysis.ipynb
├── src/
│   ├── data_loader.py
│   ├── analytics.py
│   └── visualizations.py
├── scripts/prepare_data.py
├── reports/charts/
├── docs/
├── tests/
└── README.md
```

## Requirements
Python 3.10 or later. Install packages:
```bash
python -m pip install -r requirements.txt
```

## Prepare the cleaned dataset
```bash
python -m scripts.prepare_data
```

## Run the dashboard
```bash
python -m streamlit run app.py
```

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Notebooks
Open `notebooks/NumPy_Analysis.ipynb` and `notebooks/Pandas_Analysis.ipynb` in Jupyter Notebook or VS Code and run cells from top to bottom.

## Cleaning Rules
- Exact duplicate rows are removed.
- Marks outside 0–100 are treated as missing.
- Missing marks are filled with the median for that subject, then the global median if necessary.
- Missing attendance percentages are calculated from attended/total sessions where possible; remaining missing percentages are filled with the dataset median.
- Records missing student identity, course, semester or subject are removed.
- Grades are recalculated from the cleaned marks.

## Academic Support Rule
A student is flagged for academic support when their student-semester average marks are below 50% **or** average attendance is below 75%. This is a project analysis rule, not an official institutional policy.

## Grade Scale
A+ (90–100), A (80–89.99), B (70–79.99), C (60–69.99), D (50–59.99), F (below 50). The assignment does not specify official thresholds, so the project documents these as an implementation assumption.
