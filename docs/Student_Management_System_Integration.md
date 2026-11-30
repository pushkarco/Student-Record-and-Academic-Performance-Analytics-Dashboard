# Student Record and Academic Management System Integration

Unit 5 extends the object-oriented student management design from Unit 4. The integrated `src/student_system.py` module provides:

- `Person` abstract base class and `Student` subclass for encapsulated student identity and course details.
- `Subject` model and subject catalogue.
- `AcademicRecord` abstract interface, implemented by `Examination` and `Attendance`.
- `AcademicSystem` service for persistent student, subject, marks and attendance operations.
- CSV storage for student master records, subject catalogue and student-semester-subject academic records.

## Supported Operations
| Entity | Operations |
|---|---|
| Student | Add, search, update, delete, list and generate student academic report |
| Subject | Add, list and delete from the subject catalogue |
| Examination marks | Add, update, list and delete marks by student, semester and subject |
| Attendance | Add, update, list and delete attended/total class counts; percentage is calculated automatically |

Deleting a student also deletes their academic records. Deleting a subject removes its catalogue entry and associated academic rows. Academic records are used by the analytics pipeline, so saved changes appear in dashboard summaries and visualizations after rerun.

## Persistent Files
- `data/managed/student_master.csv`
- `data/managed/subject_catalog.csv`
- `data/managed/academic_records.csv`

The initial managed data are seeded from the cleaned synthetic dataset. Use real student data only with institutional authorization, and do not commit identifiable records to a public repository.
