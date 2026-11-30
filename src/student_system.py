"""Complete OOP academic record system with CSV persistence.

This extends the Unit 4 design with Student, Subject, Examination and
Attendance objects, and connects those records to the Unit 5 analytics app.
"""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path
import pandas as pd


class Person(ABC):
    """Abstract base class for people in the academic system."""
    def __init__(self, name: str):
        self.name = name

    @property
    def name(self) -> str:
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        value = str(value).strip()
        if not value:
            raise ValueError("Name cannot be empty.")
        self.__name = value

    @abstractmethod
    def get_details(self) -> str:
        """Return a formatted person description."""


class Subject:
    """A subject offered by the academic system."""
    def __init__(self, name: str):
        name = str(name).strip()
        if not name:
            raise ValueError("Subject name cannot be empty.")
        self.__name = name

    @property
    def name(self) -> str:
        return self.__name


class AcademicRecord(ABC):
    """Abstract interface for academic record types."""
    @abstractmethod
    def summary(self) -> str:
        """Return a readable record summary."""


class Examination(AcademicRecord):
    """Examination marks, average and grade calculations."""
    def __init__(self, marks: float):
        self.marks = marks

    @property
    def marks(self) -> float:
        return self.__marks

    @marks.setter
    def marks(self, value: float) -> None:
        value = float(value)
        if not 0 <= value <= 100:
            raise ValueError("Marks must be between 0 and 100.")
        self.__marks = value

    def calculate_grade(self) -> str:
        value = self.marks
        if value >= 90: return "A+"
        if value >= 80: return "A"
        if value >= 70: return "B"
        if value >= 60: return "C"
        if value >= 50: return "D"
        return "F"

    def summary(self) -> str:
        return f"Marks: {self.marks:.2f}/100 | Grade: {self.calculate_grade()}"


class Attendance(AcademicRecord):
    """Attendance session counts and percentage calculation."""
    def __init__(self, attended: int, total: int):
        self.record_sessions(attended, total)

    @property
    def attended(self) -> int:
        return self.__attended

    @property
    def total(self) -> int:
        return self.__total

    def record_sessions(self, attended: int, total: int) -> None:
        attended, total = int(attended), int(total)
        if total <= 0:
            raise ValueError("Total classes must be greater than zero.")
        if attended < 0 or attended > total:
            raise ValueError("Attended classes must be between zero and total classes.")
        self.__attended, self.__total = attended, total

    def calculate_percentage(self) -> float:
        return self.attended / self.total * 100

    def summary(self) -> str:
        return f"Attendance: {self.attended}/{self.total} classes | {self.calculate_percentage():.2f}%"


class Student(Person):
    """Student identity and associated academic records."""
    def __init__(self, student_id: str, name: str, course: str):
        super().__init__(name)
        student_id, course = str(student_id).strip(), str(course).strip()
        if not student_id:
            raise ValueError("Student ID cannot be empty.")
        if not course:
            raise ValueError("Course cannot be empty.")
        self.__student_id = student_id
        self.course = course

    @property
    def student_id(self) -> str:
        return self.__student_id

    @property
    def course(self) -> str:
        return self.__course

    @course.setter
    def course(self, value: str) -> None:
        value = str(value).strip()
        if not value:
            raise ValueError("Course cannot be empty.")
        self.__course = value

    def get_details(self) -> str:
        return f"Student ID: {self.student_id} | Name: {self.name} | Course: {self.course}"


class AcademicSystem:
    """CSV-backed student, subject, examination and attendance manager."""
    STUDENT_COLUMNS = ["student_id", "student_name", "course"]
    RECORD_COLUMNS = ["student_id", "semester", "subject", "marks", "classes_attended", "total_classes"]
    SUBJECT_COLUMNS = ["subject"]

    def __init__(self, data_dir: str | Path, initial_records: pd.DataFrame | None = None):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.student_file = self.data_dir / "student_master.csv"
        self.record_file = self.data_dir / "academic_records.csv"
        self.subject_file = self.data_dir / "subject_catalog.csv"
        self._initialize_files(initial_records)

    @staticmethod
    def _atomic_write(frame: pd.DataFrame, path: Path, columns: list[str]) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        temp = path.with_suffix(path.suffix + ".tmp")
        frame.reindex(columns=columns).to_csv(temp, index=False)
        temp.replace(path)

    def _initialize_files(self, initial_records: pd.DataFrame | None) -> None:
        seed = initial_records.copy() if initial_records is not None else pd.DataFrame()
        if not self.student_file.exists():
            students = (seed[self.STUDENT_COLUMNS].drop_duplicates("student_id")
                        if not seed.empty else pd.DataFrame(columns=self.STUDENT_COLUMNS))
            self._atomic_write(students, self.student_file, self.STUDENT_COLUMNS)
        if not self.record_file.exists():
            records = (seed[self.RECORD_COLUMNS].drop_duplicates(["student_id", "semester", "subject"])
                       if not seed.empty else pd.DataFrame(columns=self.RECORD_COLUMNS))
            self._atomic_write(records, self.record_file, self.RECORD_COLUMNS)
        if not self.subject_file.exists():
            subjects = (seed[["subject"]].drop_duplicates().sort_values("subject")
                        if not seed.empty else pd.DataFrame(columns=self.SUBJECT_COLUMNS))
            self._atomic_write(subjects, self.subject_file, self.SUBJECT_COLUMNS)

    def list_students(self) -> pd.DataFrame:
        return pd.read_csv(self.student_file, dtype={"student_id": "string"})

    def list_subjects(self) -> list[str]:
        subjects = pd.read_csv(self.subject_file)
        return sorted(subjects["subject"].dropna().astype(str).tolist())

    def list_academic_records(self) -> pd.DataFrame:
        records = pd.read_csv(self.record_file, dtype={"student_id": "string"})
        students = self.list_students()
        if records.empty:
            return pd.DataFrame(columns=[
                "student_id", "student_name", "course", "semester", "subject", "marks",
                "classes_attended", "total_classes", "attendance_pct", "grade"
            ])
        data = records.merge(students, on="student_id", how="inner")
        data["attendance_pct"] = (data["classes_attended"] / data["total_classes"] * 100).round(2)
        data["grade"] = data["marks"].map(lambda value: Examination(value).calculate_grade())
        return data.sort_values(["student_id", "semester", "subject"]).reset_index(drop=True)

    def add_student(self, student_id: str, name: str, course: str) -> Student:
        student = Student(student_id, name, course)
        data = self.list_students()
        if student.student_id in data["student_id"].astype(str).tolist():
            raise ValueError("A student with this ID already exists.")
        data.loc[len(data)] = [student.student_id, student.name, student.course]
        self._atomic_write(data, self.student_file, self.STUDENT_COLUMNS)
        return student

    def search_student(self, student_id: str) -> Student:
        student_id = str(student_id).strip()
        data = self.list_students()
        found = data[data["student_id"].astype(str) == student_id]
        if found.empty:
            raise KeyError("Student record not found.")
        row = found.iloc[0]
        return Student(row["student_id"], row["student_name"], row["course"])

    def update_student(self, student_id: str, name: str | None = None,
                       course: str | None = None) -> Student:
        student = self.search_student(student_id)
        if name is not None:
            student.name = name
        if course is not None:
            student.course = course
        data = self.list_students()
        mask = data["student_id"].astype(str) == student.student_id
        data.loc[mask, ["student_name", "course"]] = [student.name, student.course]
        self._atomic_write(data, self.student_file, self.STUDENT_COLUMNS)
        return student

    def delete_student(self, student_id: str) -> None:
        student = self.search_student(student_id)
        students = self.list_students()
        students = students[students["student_id"].astype(str) != student.student_id]
        records = pd.read_csv(self.record_file, dtype={"student_id": "string"})
        records = records[records["student_id"].astype(str) != student.student_id]
        self._atomic_write(students, self.student_file, self.STUDENT_COLUMNS)
        self._atomic_write(records, self.record_file, self.RECORD_COLUMNS)

    def add_subject(self, subject_name: str) -> Subject:
        subject = Subject(subject_name)
        subjects = self.list_subjects()
        if subject.name in subjects:
            raise ValueError("Subject already exists in the subject catalogue.")
        self._atomic_write(pd.DataFrame({"subject": subjects + [subject.name]}),
                           self.subject_file, self.SUBJECT_COLUMNS)
        return subject

    def delete_subject(self, subject_name: str) -> None:
        subject_name = Subject(subject_name).name
        subjects = self.list_subjects()
        if subject_name not in subjects:
            raise KeyError("Subject not found.")
        self._atomic_write(pd.DataFrame({"subject": [s for s in subjects if s != subject_name]}),
                           self.subject_file, self.SUBJECT_COLUMNS)
        records = pd.read_csv(self.record_file, dtype={"student_id": "string"})
        records = records[records["subject"] != subject_name]
        self._atomic_write(records, self.record_file, self.RECORD_COLUMNS)

    def add_academic_record(self, student_id: str, semester: int, subject_name: str,
                            marks: float, classes_attended: int, total_classes: int) -> None:
        student = self.search_student(student_id)
        semester = int(semester)
        if semester < 1:
            raise ValueError("Semester must be 1 or greater.")
        subject = Subject(subject_name)
        exam = Examination(marks)
        attendance = Attendance(classes_attended, total_classes)
        records = pd.read_csv(self.record_file, dtype={"student_id": "string"})
        duplicate = records[
            (records["student_id"].astype(str) == student.student_id) &
            (records["semester"].astype(int) == semester) &
            (records["subject"] == subject.name)
        ]
        if not duplicate.empty:
            raise ValueError("This student already has a record for that subject and semester.")
        if subject.name not in self.list_subjects():
            self.add_subject(subject.name)
        records.loc[len(records)] = [student.student_id, semester, subject.name, exam.marks,
                                     attendance.attended, attendance.total]
        self._atomic_write(records, self.record_file, self.RECORD_COLUMNS)

    def update_academic_record(self, student_id: str, semester: int, subject_name: str,
                               marks: float, classes_attended: int, total_classes: int) -> None:
        student = self.search_student(student_id)
        semester = int(semester)
        exam = Examination(marks)
        attendance = Attendance(classes_attended, total_classes)
        subject_name = Subject(subject_name).name
        records = pd.read_csv(self.record_file, dtype={"student_id": "string"})
        mask = (
            (records["student_id"].astype(str) == student.student_id) &
            (records["semester"].astype(int) == semester) &
            (records["subject"] == subject_name)
        )
        if not mask.any():
            raise KeyError("Academic record not found.")
        records.loc[mask, ["marks", "classes_attended", "total_classes"]] = [
            exam.marks, attendance.attended, attendance.total
        ]
        self._atomic_write(records, self.record_file, self.RECORD_COLUMNS)

    def delete_academic_record(self, student_id: str, semester: int, subject_name: str) -> None:
        student = self.search_student(student_id)
        records = pd.read_csv(self.record_file, dtype={"student_id": "string"})
        mask = (
            (records["student_id"].astype(str) == student.student_id) &
            (records["semester"].astype(int) == int(semester)) &
            (records["subject"] == str(subject_name).strip())
        )
        if not mask.any():
            raise KeyError("Academic record not found.")
        self._atomic_write(records.loc[~mask].copy(), self.record_file, self.RECORD_COLUMNS)

    def generate_student_report(self, student_id: str) -> str:
        student = self.search_student(student_id)
        records = self.list_academic_records()
        records = records[records["student_id"].astype(str) == student.student_id]
        if records.empty:
            return student.get_details() + "\nNo academic records found."
        lines = ["STUDENT ACADEMIC REPORT", "=======================", student.get_details(), ""]
        for semester, part in records.groupby("semester"):
            lines.append(f"Semester {int(semester)}")
            for row in part.itertuples():
                exam = Examination(row.marks)
                attendance = Attendance(row.classes_attended, row.total_classes)
                lines.append(f"  {row.subject}: {exam.summary()} | {attendance.summary()}")
            lines.append(f"  Semester average: {part['marks'].mean():.2f}%")
            lines.append("")
        return "\n".join(lines)
