"""Academic Performance Analytics Dashboard and Student Record Management System."""
from pathlib import Path
import sys
import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from src.data_loader import clean_dataset
from src.student_system import AcademicSystem
from src.analytics import (
    student_performance, overall_student_performance, subject_performance,
    grade_distribution, attendance_distribution, semester_performance,
    academic_support_students, dashboard_summary,
)
from src.visualizations import (
    subject_bar, grade_pie, semester_line, marks_histogram, subject_box,
    correlation_heatmap, grade_countplot, attendance_comparison,
)

st.set_page_config(page_title="Academic Performance Analytics", page_icon="📊", layout="wide")


@st.cache_data
def load_cleaned_seed() -> pd.DataFrame:
    cleaned_path = ROOT / "data" / "processed" / "cleaned_dataset.csv"
    if cleaned_path.exists():
        return pd.read_csv(cleaned_path)
    raw_path = ROOT / "data" / "raw" / "student_dataset.csv"
    raw = pd.read_csv(raw_path)
    cleaned, _ = clean_dataset(raw)
    cleaned.to_csv(cleaned_path, index=False)
    return cleaned


seed_data = load_cleaned_seed()
system = AcademicSystem(ROOT / "data" / "managed", initial_records=seed_data)
base_frame = system.list_academic_records()

st.title("Academic Performance Analytics Dashboard")
st.caption("Student records, subject marks, attendance, grades and semester trends")

with st.sidebar:
    st.header("Dashboard Filters")
    courses = sorted(base_frame["course"].dropna().unique().tolist())
    selected_courses = st.multiselect("Course", courses, default=courses)
    semesters = sorted(base_frame["semester"].dropna().unique().tolist())
    selected_semesters = st.multiselect("Semester", semesters, default=semesters)
    subjects = sorted(base_frame["subject"].dropna().unique().tolist())
    selected_subjects = st.multiselect("Subject", subjects, default=subjects)
    uploaded_file = st.file_uploader("Import another student CSV for analysis", type=["csv"])

analysis_frame = base_frame.copy()
if uploaded_file is not None:
    uploaded_raw = pd.read_csv(uploaded_file)
    analysis_frame, upload_metrics = clean_dataset(uploaded_raw)
    st.info(
        f"Uploaded dataset cleaned: {upload_metrics['initial_rows']} rows received; "
        f"{upload_metrics['final_rows']} rows retained; "
        f"{upload_metrics['duplicate_rows_removed']} duplicates removed. "
        "Student record editing below continues to use saved project records."
    )
    courses = sorted(analysis_frame["course"].dropna().unique().tolist())
    semesters = sorted(analysis_frame["semester"].dropna().unique().tolist())
    subjects = sorted(analysis_frame["subject"].dropna().unique().tolist())
    selected_courses, selected_semesters, selected_subjects = courses, semesters, subjects

filtered = analysis_frame[
    analysis_frame["course"].isin(selected_courses)
    & analysis_frame["semester"].isin(selected_semesters)
    & analysis_frame["subject"].isin(selected_subjects)
].copy()

if filtered.empty:
    st.warning("No rows match the selected filters. Choose at least one course, semester and subject.")
    st.stop()

summary = dashboard_summary(filtered)
student_overall = overall_student_performance(filtered)
subject_stats = subject_performance(filtered)
support = academic_support_students(filtered)

st.subheader("Academic Performance Overview")
kpis = st.columns(4)
kpis[0].metric("Total Students", summary["total_students"])
kpis[1].metric("Average Marks", f"{summary['average_marks']:.2f}%")
kpis[2].metric("Highest Overall Scorer", summary["highest_scorer"], f"{summary['highest_scorer_average']:.2f}% overall average")
kpis[3].metric("Average Attendance", f"{summary['average_attendance']:.2f}%")
secondary = st.columns(2)
secondary[0].metric("Best Performing Semester", f"Semester {summary['best_semester']}", f"{summary['best_semester_average']:.2f}% average")
secondary[1].metric("Students Requiring Support", summary["support_students"], "Distinct students flagged in selected semesters")

st.subheader("Academic Performance Insights")
best_subject = subject_stats.iloc[0]
weak_subject = subject_stats.iloc[-1]
best_overall = student_overall.iloc[0]
st.write(
    f"**Highest overall performer:** {best_overall['student_name']} "
    f"({best_overall['average_marks']:.2f}% average across selected semesters). "
    f"**Top subject:** {best_subject['subject']} ({best_subject['average_marks']:.2f}%). "
    f"**Lowest subject average:** {weak_subject['subject']} ({weak_subject['average_marks']:.2f}%)."
)
st.write(
    f"**Academic support rule:** {support['student_id'].nunique()} distinct students "
    f"({len(support)} student-semester records) have an average below 50% or "
    "average attendance below 75%."
)

left, right = st.columns(2)
with left:
    st.pyplot(subject_bar(filtered), use_container_width=True)
with right:
    st.pyplot(grade_pie(filtered), use_container_width=True)
left, right = st.columns(2)
with left:
    st.pyplot(semester_line(filtered), use_container_width=True)
with right:
    st.pyplot(marks_histogram(filtered), use_container_width=True)
left, right = st.columns(2)
with left:
    st.pyplot(subject_box(filtered), use_container_width=True)
with right:
    st.pyplot(correlation_heatmap(filtered), use_container_width=True)
left, right = st.columns(2)
with left:
    st.pyplot(grade_countplot(filtered), use_container_width=True)
with right:
    st.pyplot(attendance_comparison(filtered), use_container_width=True)

st.subheader("Subject Performance")
st.dataframe(subject_stats.round(2), use_container_width=True, hide_index=True)
st.subheader("Grade Distribution")
st.dataframe(grade_distribution(filtered), use_container_width=True, hide_index=True)
st.subheader("Attendance Distribution")
st.dataframe(attendance_distribution(filtered), use_container_width=True, hide_index=True)
st.subheader("Highest Performing Students — Overall")
st.dataframe(student_overall.head(10).round(2), use_container_width=True, hide_index=True)
st.subheader("Top Student-Semester Results")
st.dataframe(student_performance(filtered).head(10).round(2), use_container_width=True, hide_index=True)
st.subheader("Students Requiring Academic Support")
st.dataframe(support.round(2), use_container_width=True, hide_index=True)

st.download_button(
    "Download Filtered Analysis CSV", filtered.to_csv(index=False).encode("utf-8"),
    "filtered_academic_analysis.csv", "text/csv",
)
report_lines = [
    "ACADEMIC PERFORMANCE SUMMARY",
    f"Students: {summary['total_students']}",
    f"Class average marks: {summary['average_marks']:.2f}%",
    f"Highest overall scorer: {summary['highest_scorer']} ({summary['highest_scorer_average']:.2f}%)",
    f"Average attendance: {summary['average_attendance']:.2f}%",
    f"Best semester: {summary['best_semester']} ({summary['best_semester_average']:.2f}%)",
    f"Distinct students requiring support: {summary['support_students']}",
]
st.download_button(
    "Download Summary Report", "\n".join(report_lines).encode("utf-8"),
    "academic_performance_summary.txt", "text/plain",
)
st.caption("The bundled dataset is synthetic demonstration data. Replace it with an authorised institutional dataset before operational use.")

# Complete student and academic record management (student, subject, marks, attendance).
st.divider()
st.header("Student Record and Academic Management")
st.caption(
    "Manage student identity, course, subject, semester marks and attendance. "
    "All changes are saved to CSV files and reflected in the dashboard on refresh."
)

master = system.list_students()
st.subheader("Student Records")
st.dataframe(master, use_container_width=True, hide_index=True)

with st.expander("Search Student and Generate Academic Report"):
    search_id = st.text_input("Student ID", key="search_student_id")
    if st.button("Search Student", key="search_student_button"):
        try:
            found = system.search_student(search_id)
            st.success(found.get_details())
            report_text = system.generate_student_report(search_id)
            st.text(report_text)
            st.download_button(
                "Download Student Academic Report", report_text.encode("utf-8"),
                f"student_report_{found.student_id}.txt", "text/plain",
                key="download_student_report",
            )
        except KeyError as error:
            st.error(str(error))

with st.expander("Add Student"):
    with st.form("add_student_form"):
        add_id = st.text_input("New Student ID")
        add_name = st.text_input("Student Name")
        add_course = st.text_input("Course / Department")
        add_student_clicked = st.form_submit_button("Add Student")
    if add_student_clicked:
        try:
            system.add_student(add_id, add_name, add_course)
            st.success("Student added successfully.")
            st.rerun()
        except ValueError as error:
            st.error(str(error))

if not master.empty:
    student_ids = master["student_id"].astype(str).tolist()
    with st.expander("Update Student"):
        selected_student_id = st.selectbox("Select student", student_ids, key="update_student_id")
        selected_student = system.search_student(selected_student_id)
        with st.form("update_student_form"):
            updated_name = st.text_input("Student Name", value=selected_student.name)
            updated_course = st.text_input("Course / Department", value=selected_student.course)
            update_student_clicked = st.form_submit_button("Save Student Changes")
        if update_student_clicked:
            try:
                system.update_student(selected_student_id, updated_name, updated_course)
                st.success("Student details updated.")
                st.rerun()
            except (ValueError, KeyError) as error:
                st.error(str(error))

    with st.expander("Delete Student and Their Academic Records"):
        delete_student_id = st.selectbox("Select student to delete", student_ids, key="delete_student_id")
        st.warning("Deleting a student also deletes their academic records from the managed project data.")
        if st.button("Delete Student", key="delete_student_button", type="secondary"):
            try:
                system.delete_student(delete_student_id)
                st.success("Student and associated academic records deleted.")
                st.rerun()
            except KeyError as error:
                st.error(str(error))

st.subheader("Subject Catalogue")
subject_col, subject_add_col = st.columns([2, 3])
with subject_col:
    st.dataframe(pd.DataFrame({"subject": system.list_subjects()}), use_container_width=True, hide_index=True)
with subject_add_col:
    with st.form("add_subject_form"):
        new_subject = st.text_input("Add a subject to the catalogue")
        add_subject_clicked = st.form_submit_button("Add Subject")
    if add_subject_clicked:
        try:
            system.add_subject(new_subject)
            st.success("Subject added to catalogue.")
            st.rerun()
        except ValueError as error:
            st.error(str(error))

if system.list_subjects():
    with st.expander("Delete Subject and Its Academic Records"):
        delete_subject_name = st.selectbox("Select subject to delete", system.list_subjects(), key="delete_subject_name")
        st.warning("Deleting a subject also deletes its marks and attendance records.")
        if st.button("Delete Subject", key="delete_subject_button", type="secondary"):
            try:
                system.delete_subject(delete_subject_name)
                st.success("Subject and associated academic records deleted.")
                st.rerun()
            except KeyError as error:
                st.error(str(error))

st.subheader("Academic Marks and Attendance Records")
managed_records = system.list_academic_records()
st.dataframe(managed_records.round(2), use_container_width=True, hide_index=True)

if not master.empty and system.list_subjects():
    with st.expander("Add Subject Marks and Attendance"):
        with st.form("add_academic_record_form"):
            record_student = st.selectbox("Student", master["student_id"].astype(str).tolist(), key="add_record_student")
            record_semester = st.number_input("Semester", min_value=1, max_value=20, value=1, step=1, key="add_record_semester")
            record_subject = st.selectbox("Subject", system.list_subjects(), key="add_record_subject")
            record_marks = st.number_input("Marks (0–100)", min_value=0.0, max_value=100.0, value=70.0, step=0.5, key="add_record_marks")
            record_total = st.number_input("Total Classes", min_value=1, max_value=500, value=40, step=1, key="add_record_total")
            record_attended = st.number_input("Classes Attended", min_value=0, max_value=int(record_total), value=min(32, int(record_total)), step=1, key="add_record_attended")
            add_record_clicked = st.form_submit_button("Save Academic Record")
        if add_record_clicked:
            try:
                system.add_academic_record(record_student, record_semester, record_subject, record_marks, record_attended, record_total)
                st.success("Marks and attendance record saved.")
                st.rerun()
            except (ValueError, KeyError) as error:
                st.error(str(error))

if not managed_records.empty:
    record_keys = [
        (str(row.student_id), int(row.semester), str(row.subject))
        for row in managed_records[["student_id", "semester", "subject"]].itertuples(index=False)
    ]
    def record_label(key):
        return f"{key[0]} | Semester {key[1]} | {key[2]}"
    with st.expander("Update Academic Record"):
        selected_record_key = st.selectbox("Select record to update", record_keys, format_func=record_label, key="update_academic_record_key")
        current_record = managed_records[
            (managed_records["student_id"].astype(str) == selected_record_key[0])
            & (managed_records["semester"].astype(int) == selected_record_key[1])
            & (managed_records["subject"] == selected_record_key[2])
        ].iloc[0]
        with st.form("update_academic_record_form"):
            edit_marks = st.number_input("Marks (0–100)", min_value=0.0, max_value=100.0, value=float(current_record.marks), step=0.5)
            edit_total = st.number_input("Total Classes", min_value=1, max_value=500, value=int(current_record.total_classes), step=1)
            edit_attended = st.number_input("Classes Attended", min_value=0, max_value=int(edit_total), value=min(int(current_record.classes_attended), int(edit_total)), step=1)
            update_record_clicked = st.form_submit_button("Update Academic Record")
        if update_record_clicked:
            try:
                system.update_academic_record(*selected_record_key, edit_marks, edit_attended, edit_total)
                st.success("Academic record updated.")
                st.rerun()
            except (ValueError, KeyError) as error:
                st.error(str(error))

    with st.expander("Delete Academic Record"):
        delete_record_key = st.selectbox("Select academic record to delete", record_keys, format_func=record_label, key="delete_academic_record_key")
        if st.button("Delete Academic Record", key="delete_academic_record_button", type="secondary"):
            try:
                system.delete_academic_record(*delete_record_key)
                st.success("Academic record deleted.")
                st.rerun()
            except KeyError as error:
                st.error(str(error))
