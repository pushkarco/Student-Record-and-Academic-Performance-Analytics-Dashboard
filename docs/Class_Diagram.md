# Class Diagram

```mermaid
classDiagram
    class Person {
      <<abstract>>
      -name: str
      +get_details()* str
    }
    class Student {
      -student_id: str
      -course: str
      +get_details() str
    }
    class Subject {
      -name: str
    }
    class AcademicRecord {
      <<abstract>>
      +summary()* str
    }
    class Examination {
      -marks: float
      +calculate_grade() str
      +summary() str
    }
    class Attendance {
      -attended: int
      -total: int
      +calculate_percentage() float
      +summary() str
    }
    class AcademicSystem {
      +add_student()
      +search_student()
      +update_student()
      +delete_student()
      +add_subject()
      +add_academic_record()
      +update_academic_record()
      +delete_academic_record()
      +generate_student_report()
    }
    Person <|-- Student
    AcademicRecord <|-- Examination
    AcademicRecord <|-- Attendance
    AcademicSystem ..> Student : manages
    AcademicSystem ..> Subject : manages
    AcademicSystem ..> Examination : records
    AcademicSystem ..> Attendance : records
```
