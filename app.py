"""Streamlit Academic Performance Analytics Dashboard."""
from pathlib import Path
import sys
import pandas as pd
import streamlit as st

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
from src.data_loader import load_dataset,clean_dataset
from src.student_records import StudentRecordManager
from src.analytics import (student_performance,subject_performance,grade_distribution,
    attendance_distribution,semester_performance,academic_support_students,dashboard_summary)
from src.visualizations import (subject_bar,grade_pie,semester_line,marks_histogram,
    subject_box,correlation_heatmap,grade_countplot)

st.set_page_config(page_title="Academic Performance Analytics",page_icon="📊",layout="wide")

@st.cache_data
def get_data():
    cleaned_path=ROOT/"data"/"processed"/"cleaned_dataset.csv"
    if cleaned_path.exists():
        return pd.read_csv(cleaned_path)
    raw=load_dataset(ROOT/"data"/"raw"/"student_dataset.csv")
    cleaned,_=clean_dataset(raw)
    return cleaned

st.title("Academic Performance Analytics Dashboard")
st.caption("Student marks, attendance, grades, subject comparisons and semester trends")
frame=get_data()
with st.sidebar:
    st.header("Dashboard Filters")
    courses=sorted(frame["course"].dropna().unique().tolist())
    selected_courses=st.multiselect("Course",courses,default=courses)
    semesters=sorted(frame["semester"].dropna().unique().tolist())
    selected_semesters=st.multiselect("Semester",semesters,default=semesters)
    subjects=sorted(frame["subject"].dropna().unique().tolist())
    selected_subjects=st.multiselect("Subject",subjects,default=subjects)
    uploaded_file=st.file_uploader("Import another student CSV",type=["csv"])
if uploaded_file is not None:
    uploaded_raw=pd.read_csv(uploaded_file)
    frame,upload_cleaning_metrics=clean_dataset(uploaded_raw)
    st.info(f"Uploaded dataset cleaned: {upload_cleaning_metrics['initial_rows']} rows received; {upload_cleaning_metrics['final_rows']} rows retained; {upload_cleaning_metrics['duplicate_rows_removed']} duplicates removed.")
    selected_courses=sorted(frame["course"].dropna().unique().tolist())
    selected_semesters=sorted(frame["semester"].dropna().unique().tolist())
    selected_subjects=sorted(frame["subject"].dropna().unique().tolist())
filtered=frame[frame["course"].isin(selected_courses)&frame["semester"].isin(selected_semesters)&frame["subject"].isin(selected_subjects)].copy()
if filtered.empty:
    st.warning("No rows match the selected filters. Choose at least one course, semester and subject.")
    st.stop()
summary=dashboard_summary(filtered)
k=st.columns(4)
k[0].metric("Total Students",summary["total_students"])
k[1].metric("Average Marks",f"{summary['average_marks']:.2f}%")
k[2].metric("Highest Scorer",summary["highest_scorer"],f"{summary['highest_scorer_average']:.2f}% average")
k[3].metric("Average Attendance",f"{summary['average_attendance']:.2f}%")
k2=st.columns(2)
k2[0].metric("Best Performing Semester",f"Semester {summary['best_semester']}",f"{summary['best_semester_average']:.2f}% average")
k2[1].metric("Students Requiring Support",summary["support_students"],"Average marks < 50% or attendance < 75%")

st.subheader("Academic Performance Insights")
subject_stats=subject_performance(filtered)
support=academic_support_students(filtered)
best_subject=subject_stats.iloc[0]
weak_subject=subject_stats.iloc[-1]
st.write(f"**Top subject:** {best_subject['subject']} ({best_subject['average_marks']:.2f}% average). **Lowest subject average:** {weak_subject['subject']} ({weak_subject['average_marks']:.2f}%).")
st.write(f"**Academic support rule:** {support['student_id'].nunique()} distinct students have an average below 50% or average attendance below 75% in the selected data.")

left,right=st.columns(2)
with left: st.pyplot(subject_bar(filtered),use_container_width=True)
with right: st.pyplot(grade_pie(filtered),use_container_width=True)
left,right=st.columns(2)
with left: st.pyplot(semester_line(filtered),use_container_width=True)
with right: st.pyplot(marks_histogram(filtered),use_container_width=True)
left,right=st.columns(2)
with left: st.pyplot(subject_box(filtered),use_container_width=True)
with right: st.pyplot(correlation_heatmap(filtered),use_container_width=True)
st.pyplot(grade_countplot(filtered),use_container_width=True)

st.subheader("Subject Performance")
st.dataframe(subject_stats.round(2),use_container_width=True,hide_index=True)
st.subheader("Grade Distribution")
st.dataframe(grade_distribution(filtered),use_container_width=True,hide_index=True)
st.subheader("Attendance Distribution")
st.dataframe(attendance_distribution(filtered),use_container_width=True,hide_index=True)
st.subheader("Highest Performing Students")
st.dataframe(student_performance(filtered).head(10).round(2),use_container_width=True,hide_index=True)
st.subheader("Students Requiring Academic Support")
st.dataframe(support.round(2),use_container_width=True,hide_index=True)
st.download_button("Download Filtered Analysis CSV",filtered.to_csv(index=False).encode("utf-8"),"filtered_academic_analysis.csv","text/csv")
report_lines=["ACADEMIC PERFORMANCE SUMMARY",f"Students: {summary['total_students']}",f"Average marks: {summary['average_marks']:.2f}%",f"Highest scorer: {summary['highest_scorer']} ({summary['highest_scorer_average']:.2f}%)",f"Average attendance: {summary['average_attendance']:.2f}%",f"Best semester: {summary['best_semester']}",f"Students requiring support: {summary['support_students']}"]
st.download_button("Download Summary Report",("\n".join(report_lines)).encode("utf-8"),"academic_performance_summary.txt","text/plain")
st.caption("Dataset is synthetic demonstration data. Replace it with an authorised institutional dataset before operational use.")

st.divider()
st.header("Student Record Management")
st.caption("Manage student identity and course records. Academic marks and attendance are analysed from the imported academic dataset above.")
manager=StudentRecordManager(ROOT/"data"/"managed"/"student_master.csv",frame)
master=manager.list_students()
st.dataframe(master,use_container_width=True,hide_index=True)
with st.expander("Search Student Record"):
    search_id=st.text_input("Enter Student ID",key="search_master_student_id")
    if st.button("Search Student",key="search_master_student_button"):
        try:
            found=manager.search_student(search_id)
            st.success(f"Found: {found['student_name']} | {found['course']} | {found['student_id']}")
        except KeyError as error:
            st.error(str(error))
with st.expander("Add Student Record"):
    with st.form("add_student_record"):
        new_id=st.text_input("Student ID")
        new_name=st.text_input("Student Name")
        new_course=st.text_input("Course")
        add_clicked=st.form_submit_button("Add Student")
    if add_clicked:
        try:
            manager.add_student(new_id,new_name,new_course)
            st.success("Student record added.")
            st.rerun()
        except ValueError as error:
            st.error(str(error))
if not master.empty:
    with st.expander("Update Student Record"):
        selected_id=st.selectbox("Select Student ID to update",master["student_id"].astype(str).tolist())
        current=manager.search_student(selected_id)
        with st.form("update_student_record"):
            updated_name=st.text_input("Student Name",value=str(current["student_name"]))
            updated_course=st.text_input("Course",value=str(current["course"]))
            update_clicked=st.form_submit_button("Save Changes")
        if update_clicked:
            try:
                manager.update_student(selected_id,updated_name,updated_course)
                st.success("Student record updated.")
                st.rerun()
            except (ValueError,KeyError) as error:
                st.error(str(error))
    with st.expander("Delete Student Record"):
        delete_id=st.selectbox("Select Student ID to delete",master["student_id"].astype(str).tolist(),key="delete_student_id")
        if st.button("Delete Selected Student",type="secondary"):
            try:
                manager.delete_student(delete_id)
                st.success("Student record deleted from the master list.")
                st.rerun()
            except KeyError as error:
                st.error(str(error))
