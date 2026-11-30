# NumPy Implementation

`src/analytics.py` converts cleaned Pandas numeric columns to NumPy arrays and applies `numpy.mean`, `numpy.median`, `numpy.max`, `numpy.min` and `numpy.std` to marks and attendance. The `numpy_statistics()` function returns a count and handles empty input by returning NaN statistics.

The NumPy notebook also calculates each attendance percentage directly from attended and total class counts:

```
Attendance Percentage = (Classes Attended / Total Classes) × 100
```

It uses `numpy.divide()` with a `where` condition to avoid division by zero, then compares the computed percentages with the cleaned dataset's attendance column.
