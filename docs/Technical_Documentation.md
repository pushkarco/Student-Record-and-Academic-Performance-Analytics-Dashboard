# Technical Documentation

## Architecture
- `app.py`: Streamlit dashboard, filters, data upload and student master-record interface.
- `src/data_loader.py`: CSV import, schema validation and data cleaning.
- `src/analytics.py`: NumPy statistics and Pandas academic aggregation.
- `src/visualizations.py`: Matplotlib and Seaborn charts.
- `src/student_records.py`: Student master-record CSV add, search, update and delete operations.
- `scripts/prepare_data.py`: repeatable raw-to-cleaned dataset pipeline.
- `notebooks/`: separate NumPy and Pandas analytical workflows.
- `tests/`: automated checks for data cleaning, statistics, visualizations and student records.

## Data Flow
Raw CSV → load and schema validation → cleaning and grade calculation → cleaned CSV → NumPy/Pandas analytics → visualizations and Streamlit dashboard → CSV/text exports.

Student master identity/course data is stored separately in `data/managed/student_master.csv`.

## Reproducibility
All bundled source data are synthetic. Cleaning metrics are written to `docs/cleaning_metrics.json`. Dependencies are listed in `requirements.txt`. Run tests using `python -m unittest discover -s tests -v`.
