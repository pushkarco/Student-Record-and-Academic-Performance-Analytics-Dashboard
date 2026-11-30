"""Student master-record CRUD operations backed by a CSV file."""
from pathlib import Path
import pandas as pd


class StudentRecordManager:
    COLUMNS = ["student_id", "student_name", "course"]

    def __init__(self, file_path: str | Path, initial_records: pd.DataFrame | None = None):
        self.file_path = Path(file_path)
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            if initial_records is not None and not initial_records.empty:
                seed = initial_records[self.COLUMNS].drop_duplicates("student_id").copy()
            else:
                seed = pd.DataFrame(columns=self.COLUMNS)
            self._write(seed)

    def list_students(self) -> pd.DataFrame:
        return pd.read_csv(self.file_path, dtype={"student_id": "string"})

    def _write(self, frame: pd.DataFrame) -> None:
        data = frame[self.COLUMNS].copy()
        temp = self.file_path.with_suffix(".csv.tmp")
        data.to_csv(temp, index=False)
        temp.replace(self.file_path)

    def add_student(self, student_id: str, student_name: str, course: str) -> None:
        student_id, student_name, course = map(lambda v: str(v).strip(), (student_id, student_name, course))
        if not student_id or not student_name or not course:
            raise ValueError("Student ID, name and course are required.")
        data = self.list_students()
        if student_id in data["student_id"].astype(str).tolist():
            raise ValueError("Student ID already exists.")
        data.loc[len(data)] = [student_id, student_name, course]
        self._write(data)

    def search_student(self, student_id: str) -> dict:
        data = self.list_students()
        match = data[data["student_id"].astype(str) == str(student_id).strip()]
        if match.empty:
            raise KeyError("Student record not found.")
        return match.iloc[0].to_dict()

    def update_student(self, student_id: str, student_name: str | None = None, course: str | None = None) -> None:
        data = self.list_students()
        mask = data["student_id"].astype(str) == str(student_id).strip()
        if not mask.any():
            raise KeyError("Student record not found.")
        if student_name is not None:
            student_name = str(student_name).strip()
            if not student_name:
                raise ValueError("Student name cannot be empty.")
            data.loc[mask, "student_name"] = student_name
        if course is not None:
            course = str(course).strip()
            if not course:
                raise ValueError("Course cannot be empty.")
            data.loc[mask, "course"] = course
        self._write(data)

    def delete_student(self, student_id: str) -> None:
        data = self.list_students()
        mask = data["student_id"].astype(str) == str(student_id).strip()
        if not mask.any():
            raise KeyError("Student record not found.")
        self._write(data.loc[~mask].reset_index(drop=True))
