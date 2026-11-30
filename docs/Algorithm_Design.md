# Algorithm Design

## Read Student Records
1. Open the selected CSV file with Pandas.
2. Validate the required columns.
3. Return the imported DataFrame or report missing columns.

## Calculate Averages and Identify Toppers
1. Convert marks to numeric values.
2. Group by student, course and semester.
3. Calculate mean marks for each student-semester.
4. Sort averages in descending order and select the highest record.

## Grade Distribution
1. Assign a grade to each cleaned mark using the documented thresholds.
2. Count records for A+, A, B, C, D and F.

## Attendance Analysis
1. Recalculate percentage from attended and total sessions when the percentage is missing.
2. Group percentages into distribution bands.
3. Calculate attendance descriptive statistics.

## Subject-wise Performance
1. Group cleaned rows by subject.
2. Calculate average and median marks.
3. Sort subjects by average marks.

## Summary Report
1. Calculate total students, class average, top scorer, attendance and best semester.
2. Identify support candidates using the documented marks/attendance rule.
3. Format the results and export a text summary.
