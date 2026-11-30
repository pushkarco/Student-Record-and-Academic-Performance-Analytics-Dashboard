# Data Cleaning Report

The raw dataset deliberately contains quality issues so the cleaning pipeline can be demonstrated. Metrics below are calculated by `src/data_loader.py` when `scripts/prepare_data.py` runs.

| Metric | Result |
|---|---:|
| Initial Rows | 152 |
| Duplicate Rows Removed | 2 |
| Invalid Marks Set Missing | 3 |
| Missing Marks Imputed | 7 |
| Invalid Attendance Session Records | 0 |
| Missing Attendance Percentage Before Recalculation | 3 |
| Attendance Values Imputed After Recalculation | 0 |
| Records Missing Identity Removed | 0 |
| Final Rows | 150 |
| Final Missing Values | 0 |

The seven imputed marks consist of four originally blank marks plus three marks outside the valid 0–100 range.

## Cleaning Rules
- Exact duplicate rows are removed.
- Column names are normalized to lowercase and trimmed.
- Numeric fields are converted; unparsable values become missing.
- Marks outside 0–100 are treated as missing and imputed with subject median, then global median fallback.
- Negative attended counts, non-positive total class counts, attended counts above total, and attendance percentages outside 0–100 are invalidated.
- Missing attendance percentages are recalculated from session counts where possible; remaining gaps use median attendance.
- Rows missing student ID, name, course, semester or subject are removed.
- Grades are recalculated from cleaned marks.
