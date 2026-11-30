# Technical Documentation

## Architecture
- `app.py`: Streamlit dashboard and filter-driven presentation.
- `src/data_loader.py`: CSV import, schema validation and data cleaning.
- `src/analytics.py`: NumPy statistics and Pandas academic aggregation.
- `src/visualizations.py`: Matplotlib and Seaborn charts.
- `scripts/prepare_data.py`: repeatable raw-to-cleaned dataset pipeline.
- `notebooks/`: separate NumPy and Pandas analytical workflows.
- `tests/`: automated checks for data cleaning and analytical calculations.

## Data Flow
Raw CSV → load and schema validation → cleaning and grade calculation → cleaned CSV → analytics functions → visualizations and Streamlit dashboard → CSV/text exports.

## Reproducibility
All source data are synthetic. Cleaning metrics are written to `docs/cleaning_metrics.json`. Dependencies are listed in `requirements.txt`. Run tests using `python -m unittest discover -s tests -v`.
