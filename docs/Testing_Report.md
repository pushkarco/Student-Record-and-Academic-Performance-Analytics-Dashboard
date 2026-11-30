# Testing Report

The project test suite was run locally with Python using:

```bash
python -m unittest discover -s tests -v
```

**Result: 12 tests passed, 0 failures, 0 errors.**

| Validation area | Verification |
|---|---|
| Imported dataset | CSV schema and import tested |
| Data cleaning | Duplicate removal, missing values, invalid marks and grade creation tested |
| Statistical calculations | NumPy mean, median and maximum checked on a known sample |
| Pandas summaries | Student averages, subject averages and semester summaries checked |
| Dashboard outputs | KPI summary and academic support calculation tested |
| Charts | All seven chart functions rendered and returned Matplotlib figures |
| Analysis reports | EDA and cleaning metrics are generated from the processed dataset |

The Streamlit interface requires the dependencies listed in `requirements.txt`. Run it locally and verify the filter controls, upload control, dashboard tables and downloads as a final manual user test.
