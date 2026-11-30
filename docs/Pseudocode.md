# Pseudocode Development

## Read CSV Files
```
BEGIN
  INPUT CSV file path
  READ CSV using Pandas
  CHECK all required columns exist
  IF columns missing THEN DISPLAY schema error
  ELSE RETURN DataFrame
END
```

## Compute Class Statistics
```
BEGIN
  READ cleaned marks and attendance arrays
  CALCULATE mean, median, maximum, minimum and standard deviation using NumPy
  GROUP records by subject and semester using Pandas
  CALCULATE class and subject averages
  RETURN statistics
END
```

## Identify High-performing Students
```
BEGIN
  GROUP records by student, course and semester
  CALCULATE each student-semester average
  SORT averages in descending order
  DISPLAY the highest records
END
```

## Create Visualizations
```
BEGIN
  READ filtered cleaned DataFrame
  CREATE subject bar chart and grade pie chart
  CREATE semester line graph and marks histogram
  CREATE subject box plot and correlation heatmap
  CREATE grade count plot
  DISPLAY charts in dashboard
END
```

## Export Reports
```
BEGIN
  CALCULATE dashboard summary and academic insights
  FORMAT summary report text
  CONVERT filtered DataFrame to CSV
  ENABLE CSV and text report downloads
END
```
