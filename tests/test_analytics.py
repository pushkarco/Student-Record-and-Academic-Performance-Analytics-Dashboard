import sys, tempfile, unittest
from pathlib import Path
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.analytics import calculate_grade,numpy_statistics,student_performance,subject_performance,grade_distribution,attendance_distribution,semester_performance,academic_support_students,dashboard_summary
from src.data_loader import clean_dataset,load_dataset
from src.student_records import StudentRecordManager
from src.visualizations import subject_bar,grade_pie,semester_line,marks_histogram,subject_box,correlation_heatmap,grade_countplot

class AnalyticsTests(unittest.TestCase):
    def sample(self):
        return pd.DataFrame([
            {"student_id":"S1","student_name":"A","course":"AI","semester":1,"subject":"Math","marks":90,"classes_attended":9,"total_classes":10,"attendance_pct":90},
            {"student_id":"S1","student_name":"A","course":"AI","semester":1,"subject":"Python","marks":80,"classes_attended":8,"total_classes":10,"attendance_pct":80},
            {"student_id":"S2","student_name":"B","course":"AI","semester":1,"subject":"Math","marks":40,"classes_attended":5,"total_classes":10,"attendance_pct":50},
        ])
    def test_grade_boundaries(self):
        self.assertEqual(calculate_grade(90),"A+");self.assertEqual(calculate_grade(49.9),"F")
        with self.assertRaises(ValueError): calculate_grade(101)
    def test_numpy_statistics(self):
        s=numpy_statistics(pd.Series([10,20,30]));self.assertEqual(s["mean"],20);self.assertEqual(s["median"],20);self.assertEqual(s["maximum"],30)
    def test_cleaning_duplicates_missing_and_grades(self):
        f=self.sample();f=pd.concat([f,f.iloc[[0]]],ignore_index=True);f.loc[1,"marks"]=None
        clean,report=clean_dataset(f);self.assertEqual(report["duplicate_rows_removed"],1);self.assertEqual(clean.isna().sum().sum(),0);self.assertIn("grade",clean.columns)
    def test_student_summary(self):
        p=student_performance(self.sample());self.assertEqual(len(p),2);self.assertAlmostEqual(float(p.loc[p.student_id=="S1","average_marks"].iloc[0]),85)
    def test_subject_summary(self):
        self.assertEqual(subject_performance(self.sample()).iloc[0]["subject"],"Python")
    def test_grade_distribution(self):
        self.assertEqual(int(grade_distribution(self.sample().assign(grade=["A+","A","F"]))["count"].sum()),3)
    def test_attendance_distribution(self):
        self.assertEqual(int(attendance_distribution(self.sample())["records"].sum()),3)
    def test_semester_performance(self):
        self.assertEqual(int(semester_performance(self.sample()).iloc[0]["semester"]),1)
    def test_support_rule(self):
        self.assertGreaterEqual(academic_support_students(self.sample())["student_id"].nunique(),1)
    def test_dashboard_summary(self):
        result=dashboard_summary(self.sample())
        self.assertEqual(result["total_students"],2)
        self.assertEqual(result["highest_scorer"],"A")
    def test_all_chart_types_render(self):
        frame=pd.read_csv(ROOT/"data/processed/cleaned_dataset.csv")
        functions=[subject_bar,grade_pie,semester_line,marks_histogram,subject_box,correlation_heatmap,grade_countplot]
        import matplotlib.pyplot as plt
        for function in functions:
            fig=function(frame)
            self.assertGreater(len(fig.axes),0)
            plt.close(fig)
    def test_csv_import(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/"data.csv";self.sample().to_csv(p,index=False);self.assertEqual(len(load_dataset(p)),3)
    def test_student_master_add_search_update_delete(self):
        with tempfile.TemporaryDirectory() as folder:
            manager=StudentRecordManager(Path(folder)/"student_master.csv")
            manager.add_student("S1","Asha","AI")
            self.assertEqual(manager.search_student("S1")["student_name"],"Asha")
            manager.update_student("S1",student_name="Asha Patil",course="Data Science")
            self.assertEqual(manager.search_student("S1")["course"],"Data Science")
            manager.delete_student("S1")
            self.assertTrue(manager.list_students().empty)
    def test_student_master_duplicate_and_missing(self):
        with tempfile.TemporaryDirectory() as folder:
            manager=StudentRecordManager(Path(folder)/"student_master.csv")
            manager.add_student("S1","Asha","AI")
            with self.assertRaises(ValueError): manager.add_student("S1","Ravi","AI")
            with self.assertRaises(KeyError): manager.search_student("S9")

if __name__=="__main__": unittest.main()
