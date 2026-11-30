# Data Cleaning Report

The raw dataset deliberately contains quality issues so the cleaning pipeline can be demonstrated. Metrics below are calculated by `src/data_loader.py` when `scripts/prepare_data.py` runs.

| Metric | Result |
|---|---:|
| Initial Rows | 603 |
| Duplicate Rows Removed | 3 |
| Invalid Marks Set Missing | 3 |
| Missing Marks Imputed | 9 |
| Invalid Attendance Records | 0 |
| Missing Attendance Pct Before Recalculation | 6 |
| Attendance Values Imputed After Recalculation | 0 |
| Records Missing Identity Removed | 0 |
| Final Rows | 600 |
| Final Missing Values | 0 |

## Cleaning Rules
- Exact duplicate rows are removed.
- Numeric fields are converted; unparsable values become missing.
- Marks outside 0–100 are treated as missing and imputed with subject median, then global median fallback.
- Missing attendance percentages are recalculated from session counts where possible; remaining gaps use median attendance.
- Rows missing student ID, name, course, semester or subject are removed.
- Grades are recalculated from cleaned marks.
