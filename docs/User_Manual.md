# User Manual

## Installation
Install Python 3.10+, open the project folder in a terminal and install packages:
```
python -m pip install -r requirements.txt
```

## Prepare Data
The repository includes synthetic raw data. To clean and prepare it:
```
python -m scripts.prepare_data
```

## Open Dashboard
```
python -m streamlit run app.py
```
Streamlit opens the dashboard in a browser. Filter courses, semesters and subjects in the sidebar. Review KPIs, charts, tables and academic insights. Download the filtered CSV or summary report using the buttons at the bottom. The CSV uploader accepts other datasets with the documented schema.

## Run Notebooks
Open either notebook in Jupyter or VS Code. Run cells in order, starting with imports and data loading.

## Use Your Own Dataset
Keep the column names described in `Dataset_Description.md`, place an authorised CSV at `data/raw/student_dataset.csv`, and rerun the preparation script. Keep personal student data private and do not publish identifiable records in a public repository.
