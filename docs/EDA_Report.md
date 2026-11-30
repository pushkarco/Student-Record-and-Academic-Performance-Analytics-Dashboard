# Exploratory Data Analysis — Computed Results

**Dataset note:** all student records are synthetic demonstration data. The report below is calculated from the 150-row cleaned dataset.

## Overall Class Summary
- Unique students: 10
- Cleaned student-subject-semester records: 150
- Class average marks: 70.07%
- Median marks: 69.50%
- Standard deviation of marks (population): 13.29
- Average attendance: 79.00%
- Highest overall student average across all selected semesters: Student 07 (86.73%)
- Best semester by class average: Semester 3 (72.66%)
- Students requiring academic support: 6 distinct students across 7 student-semester records

## Overall Student Ranking
The overall ranking groups all subject records for each student across the selected semesters. It is distinct from the student-semester ranking.

| Rank | Student | Course | Overall average | Average attendance | Grade |
|---:|---|---|---:|---:|---|
| 1 | Student 07 | AI & Data Science | 86.73 | 77.00 | A |
| 2 | Student 10 | AI & Data Science | 80.30 | 76.67 | A |
| 3 | Student 09 | Information Technology | 76.80 | 78.67 | B |
| 4 | Student 01 | AI & Data Science | 76.60 | 78.33 | B |
| 5 | Student 04 | AI & Data Science | 68.40 | 80.00 | C |

## Subject Averages
| Subject | Average | Median | Records |
|---|---:|---:|---:|
| Data Structures | 71.97 | 71.00 | 30 |
| Mathematics | 70.87 | 75.00 | 30 |
| Python Programming | 70.67 | 70.00 | 30 |
| Physics | 68.90 | 69.00 | 30 |
| Chemistry | 67.93 | 63.50 | 30 |

## Grade Distribution
| Grade | Count |
|---|---:|
| A+ | 9 |
| A | 30 |
| B | 36 |
| C | 37 |
| D | 31 |
| F | 7 |

## Attendance Distribution
| Attendance band | Records |
|---|---:|
| Below 60% | 0 |
| 60–74% | 58 |
| 75–89% | 54 |
| 90–100% | 38 |

## Average Attendance by Course
| Course | Average attendance |
|---|---:|
| Information Technology | 79.72% |
| Computer Engineering | 79.61% |
| AI & Data Science | 78.00% |

## Semester Performance
| Semester | Average marks | Average attendance |
|---:|---:|---:|
| 1 | 67.25 | 77.20 |
| 2 | 70.29 | 80.80 |
| 3 | 72.66 | 79.00 |

## Highest Student-Semester Results
| Student | Semester | Average marks | Average attendance | Grade |
|---|---:|---:|---:|---|
| Student 07 | 3 | 89.80 | 71.50 | A |
| Student 07 | 2 | 89.20 | 87.50 | A |
| Student 10 | 3 | 82.60 | 77.50 | A |
| Student 01 | 3 | 81.80 | 83.00 | A |
| Student 07 | 1 | 81.20 | 72.00 | A |

## Academic Support Candidates
Seven student-semester records from six distinct students are flagged using the documented project rule: average marks below 50% **or** average attendance below 75%. The KPI counts distinct students, while the support table lists semester-level records.
