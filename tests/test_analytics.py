"""Automated tests for analytics, visualization and complete student management."""
import sys
import tempfile
import unittest
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.analytics import (calculate_grade,numpy_statistics,student_performance,overall_student_performance,subject_performance,grade_distribution,attendance_distribution,semester_performance,academic_support_students,dashboard_summary)
from src.data_loader import clean_dataset,load_dataset
from src.student_system import AcademicSystem,Attendance,Examination,Person,Student,Subject
from src.visualizations import (subject_bar,grade_pie,semester_line,marks_histogram,subject_box,correlation_heatmap,grade_countplot,attendance_comparison)

class AnalyticsTests(unittest.TestCase):
    def sample(self):
        return pd.DataFrame([
            {"student_id":"S1","student_name":"A","course":"AI","semester":1,"subject":"Math","marks":90,"classes_attended":9,"total_classes":10,"attendance_pct":90,"grade":"A+"},
            {"student_id":"S1","student_name":"A","course":"AI","semester":1,"subject":"Python","marks":80,"classes_attended":8,"total_classes":10,"attendance_pct":80,"grade":"A"},
            {"student_id":"S2","student_name":"B","course":"AI","semester":1,"subject":"Math","marks":40,"classes_attended":5,"total_classes":10,"attendance_pct":50,"grade":"F"},
        ])
    def setUp(self):
        self.data=pd.read_csv(ROOT/"data/processed/cleaned_dataset.csv")
    def test_grade_boundaries(self):
        self.assertEqual(calculate_grade(90),"A+");self.assertEqual(calculate_grade(49.9),"F")
        with self.assertRaises(ValueError): calculate_grade(101)
    def test_numpy_statistics(self):
        result=numpy_statistics(pd.Series([10,20,30]))
        self.assertEqual(result["mean"],20);self.assertEqual(result["median"],20)
        self.assertEqual(result["maximum"],30);self.assertEqual(result["minimum"],10)
    def test_cleaning_duplicates_missing_and_grades(self):
        frame=self.sample();frame=pd.concat([frame,frame.iloc[[0]]],ignore_index=True);frame.loc[1,"marks"]=None
        cleaned,report=clean_dataset(frame)
        self.assertEqual(report["duplicate_rows_removed"],1);self.assertEqual(int(cleaned.isna().sum().sum()),0)
        self.assertIn("grade",cleaned.columns)
    def test_student_semester_summary(self):
        result=student_performance(self.sample())
        self.assertEqual(len(result),2)
        self.assertAlmostEqual(float(result.loc[result.student_id=="S1","average_marks"].iloc[0]),85)
    def test_overall_student_summary_across_semesters(self):
        frame=self.sample();extra=frame.iloc[[0]].copy();extra["semester"]=2;extra["marks"]=70;extra["grade"]="B"
        overall=overall_student_performance(pd.concat([frame,extra],ignore_index=True))
        self.assertEqual(len(overall),2)
        self.assertAlmostEqual(float(overall[overall.student_id=="S1"].iloc[0].average_marks),80)
    def test_subject_summary(self):
        self.assertEqual(subject_performance(self.sample()).iloc[0]["subject"],"Python")
    def test_grade_distribution(self):
        self.assertEqual(int(grade_distribution(self.sample())["count"].sum()),3)
    def test_attendance_distribution(self):
        self.assertEqual(int(attendance_distribution(self.sample())["records"].sum()),3)
    def test_semester_performance(self):
        self.assertEqual(int(semester_performance(self.sample()).iloc[0]["semester"]),1)
    def test_support_rule(self):
        self.assertGreaterEqual(academic_support_students(self.sample())["student_id"].nunique(),1)
    def test_dashboard_summary_uses_overall_student_average(self):
        result=dashboard_summary(self.data)
        self.assertEqual(result["total_students"],10);self.assertEqual(result["highest_scorer"],"Student 07")
        self.assertAlmostEqual(result["highest_scorer_average"],86.733333,places=5)
    def test_cleaned_dataset_manual_checks(self):
        self.assertEqual(len(self.data),150);self.assertEqual(int(self.data.isna().sum().sum()),0)
        self.assertAlmostEqual(float(self.data["marks"].mean()),70.0666667,places=5)
        self.assertAlmostEqual(float(self.data["attendance_pct"].mean()),79.0,places=5)
    def test_all_chart_types_and_attendance_comparison_render(self):
        import matplotlib.pyplot as plt
        funcs=[subject_bar,grade_pie,semester_line,marks_histogram,subject_box,correlation_heatmap,grade_countplot,attendance_comparison]
        for fn in funcs:
            fig=fn(self.data);self.assertGreater(len(fig.axes),0);plt.close(fig)
    def test_csv_import(self):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"data.csv";self.sample().drop(columns="grade").to_csv(path,index=False)
            self.assertEqual(len(load_dataset(path)),3)

class StudentSystemTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.addCleanup(self.temp.cleanup)
        self.seed=pd.read_csv(ROOT/"data/processed/cleaned_dataset.csv").head(5)
        self.system=AcademicSystem(Path(self.temp.name),self.seed)
    def test_oop_models_and_abstraction(self):
        student=Student("X1","Test","AI");subject=Subject("Math");exam=Examination(88);attendance=Attendance(36,40)
        self.assertIsInstance(student,Person);self.assertEqual(subject.name,"Math")
        self.assertEqual(exam.calculate_grade(),"A");self.assertEqual(attendance.calculate_percentage(),90)
        self.assertIn("Attendance",attendance.summary())
    def test_seed_creates_student_subject_and_academic_records(self):
        self.assertEqual(len(self.system.list_students()),1);self.assertEqual(len(self.system.list_academic_records()),5)
        self.assertIn("Chemistry",self.system.list_subjects())
    def test_student_add_search_update(self):
        self.system.add_student("S2","B","Computer Engineering")
        self.assertEqual(self.system.search_student("S2").name,"B")
        self.system.update_student("S2",name="B Updated",course="IT")
        self.assertEqual(self.system.search_student("S2").course,"IT")
    def test_duplicate_student_rejected(self):
        with self.assertRaises(ValueError): self.system.add_student("STU001","Duplicate","AI")
    def test_student_delete_cascades_academic_records(self):
        before=len(self.system.list_academic_records());self.system.delete_student("STU001")
        self.assertTrue(self.system.list_students().empty);self.assertTrue(self.system.list_academic_records().empty)
        self.assertGreater(before,0)
    def test_subject_add_and_duplicate_validation(self):
        self.system.add_subject("New Subject");self.assertIn("New Subject",self.system.list_subjects())
        with self.assertRaises(ValueError): self.system.add_subject("New Subject")
    def test_add_academic_record_calculates_attendance_and_grade(self):
        self.system.add_student("S2","B","IT")
        self.system.add_academic_record("S2",1,"New Subject",84,36,40)
        row=self.system.list_academic_records().query("student_id == 'S2'").iloc[0]
        self.assertAlmostEqual(float(row.attendance_pct),90);self.assertEqual(row.grade,"A")
    def test_duplicate_academic_record_rejected(self):
        row=self.system.list_academic_records().iloc[0]
        with self.assertRaises(ValueError): self.system.add_academic_record(row.student_id,row.semester,row.subject,70,30,40)
    def test_update_academic_record(self):
        row=self.system.list_academic_records().iloc[0]
        self.system.update_academic_record(row.student_id,row.semester,row.subject,95,38,40)
        updated=self.system.list_academic_records().iloc[0]
        self.assertEqual(float(updated.marks),95);self.assertEqual(float(updated.attendance_pct),95)
    def test_delete_academic_record(self):
        row=self.system.list_academic_records().iloc[0];initial=len(self.system.list_academic_records())
        self.system.delete_academic_record(row.student_id,row.semester,row.subject)
        self.assertEqual(len(self.system.list_academic_records()),initial-1)
    def test_invalid_marks_and_attendance_rejected(self):
        self.system.add_student("S2","B","IT")
        with self.assertRaises(ValueError): self.system.add_academic_record("S2",1,"Math",120,20,40)
        with self.assertRaises(ValueError): self.system.add_academic_record("S2",1,"Math",70,45,40)
    def test_student_report_contains_marks_and_attendance(self):
        row=self.system.list_academic_records().iloc[0];report=self.system.generate_student_report(row.student_id)
        self.assertIn("STUDENT ACADEMIC REPORT",report);self.assertIn("Attendance",report);self.assertIn("Semester",report)

if __name__=="__main__": unittest.main(verbosity=2)
