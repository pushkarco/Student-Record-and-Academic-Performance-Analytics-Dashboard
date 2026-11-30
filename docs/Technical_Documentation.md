# Technical Documentation

## Architecture
- `app.py`: Streamlit dashboard, filters, CSV upload and full student/academic record interface.
- `src/student_system.py`: OOP entities and CSV-backed student, subject, examination and attendance management.
- `src/data_loader.py`: CSV import, schema validation and data cleaning.
- `src/analytics.py`: NumPy statistics and Pandas academic aggregation.
- `src/visualizations.py`: Matplotlib and Seaborn charts.
- `scripts/prepare_data.py`: repeatable raw-to-cleaned data pipeline.
- `scripts/export_charts.py`: static chart image generation.
- `notebooks/`: separate NumPy and Pandas analytical workflows.
- `tests/`: automated analytics, model, persistence, CRUD and visualization tests.

## Object Model
`Person` is an abstract base class. `Student` inherits from `Person`. `Subject` represents the subject catalogue. `AcademicRecord` is an abstract interface implemented by `Examination` and `Attendance`. `AcademicSystem` coordinates entities and persists their information.

Encapsulation uses private attributes and validated properties. Inheritance is demonstrated by `Student(Person)`. Abstraction is demonstrated by `Person` and `AcademicRecord`. Polymorphism is demonstrated by the `summary()` implementations of `Examination` and `Attendance`.

## Persistent Data
- `data/managed/student_master.csv`: student ID, name and course.
- `data/managed/subject_catalog.csv`: subject catalogue.
- `data/managed/academic_records.csv`: student ID, semester, subject, marks, classes attended and total classes.

Attendance percentages and grades are derived when records are loaded for analysis. CSV updates use a temporary file followed by replacement to reduce partial writes.

## Data Flow
Raw CSV → schema validation → cleaning and grade assignment → cleaned CSV → NumPy/Pandas analytics → charts and dashboard → filtered CSV/text report exports.

The managed academic-record CSV is the dashboard's default live source. Changes made through the Student Record and Academic Management interface are written to CSV and reflected in analytics on rerun.

## Reproducibility and Testing
All bundled student records are synthetic. Cleaning metrics are written to `docs/cleaning_metrics.json`. Install dependencies from `requirements.txt`. Run tests using `python -m unittest discover -s tests -v`.
