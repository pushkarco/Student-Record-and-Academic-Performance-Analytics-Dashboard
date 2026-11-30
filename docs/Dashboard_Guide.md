# Dashboard Guide

1. Install dependencies using `python -m pip install -r requirements.txt`.
2. Prepare the cleaned CSV with `python -m scripts.prepare_data`.
3. Start the dashboard with `python -m streamlit run app.py`.
4. Filter by course, semester and subject in the sidebar.
5. Review total students, class average, highest overall scorer, average attendance, best semester and support count.
6. Review the overall student ranking and the separate student-semester ranking.
7. Inspect subject performance, grade distribution, attendance distribution, student marks, class averages and semester trends in charts and tables.
8. Use the CSV uploader to analyse another dataset. Uploaded data is used for the current analysis and does not overwrite managed records.
9. Download the filtered analysis CSV or summary text report.
10. At the bottom of the dashboard, manage students, subjects, subject marks and attendance. Changes persist to `data/managed/` and feed the default dashboard data on rerun.

The support KPI counts distinct students. The academic support table lists individual student-semester records flagged by the project rule.
