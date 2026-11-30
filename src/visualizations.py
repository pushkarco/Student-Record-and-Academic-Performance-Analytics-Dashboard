"""Matplotlib and Seaborn visualizations for student academic analytics."""
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid", context="notebook")


def subject_bar(frame):
    data = frame.groupby("subject", as_index=False)["marks"].mean().sort_values("marks", ascending=False)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    sns.barplot(data=data, x="subject", y="marks", hue="subject", palette="deep", legend=False, ax=ax)
    ax.set(title="Average Marks by Subject", xlabel="Subject", ylabel="Average marks (%)", ylim=(0, 100))
    ax.tick_params(axis="x", rotation=25)
    fig.tight_layout()
    return fig


def grade_pie(frame):
    counts = frame["grade"].value_counts().reindex(["A+", "A", "B", "C", "D", "F"], fill_value=0)
    fig, ax = plt.subplots(figsize=(6, 5))
    ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", startangle=90)
    ax.set_title("Grade Distribution")
    fig.tight_layout()
    return fig


def semester_line(frame):
    data = frame.groupby("semester", as_index=False)["marks"].mean()
    fig, ax = plt.subplots(figsize=(8, 4.5))
    sns.lineplot(data=data, x="semester", y="marks", marker="o", color="#4c72b0", ax=ax)
    ax.set(title="Average Marks Across Semesters", xlabel="Semester", ylabel="Average marks (%)", ylim=(0, 100))
    fig.tight_layout()
    return fig


def marks_histogram(frame):
    fig, ax = plt.subplots(figsize=(8, 4.5))
    sns.histplot(data=frame, x="marks", bins=12, kde=True, color="#4c72b0", ax=ax)
    ax.set(title="Distribution of Marks", xlabel="Marks (%)", ylabel="Frequency")
    fig.tight_layout()
    return fig


def subject_box(frame):
    fig, ax = plt.subplots(figsize=(9, 4.8))
    sns.boxplot(data=frame, x="subject", y="marks", hue="subject", palette="deep", legend=False, ax=ax)
    ax.set(title="Marks Spread by Subject", xlabel="Subject", ylabel="Marks (%)")
    ax.tick_params(axis="x", rotation=25)
    fig.tight_layout()
    return fig


def correlation_heatmap(frame):
    numeric = frame[["marks", "attendance_pct", "semester", "classes_attended", "total_classes"]].corr(numeric_only=True)
    fig, ax = plt.subplots(figsize=(7, 5))
    sns.heatmap(numeric, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
    ax.set_title("Academic Variables Correlation")
    fig.tight_layout()
    return fig


def grade_countplot(frame):
    order = ["A+", "A", "B", "C", "D", "F"]
    fig, ax = plt.subplots(figsize=(7, 4))
    sns.countplot(data=frame, x="grade", order=order, hue="grade", palette="deep", legend=False, ax=ax)
    ax.set(title="Grade Counts", xlabel="Grade", ylabel="Number of subject records")
    fig.tight_layout()
    return fig


def attendance_comparison(frame):
    """Compare mean attendance across courses and show a 75% reference line."""
    data = (frame.groupby("course", as_index=False)["attendance_pct"].mean()
            .sort_values("attendance_pct", ascending=False))
    fig, ax = plt.subplots(figsize=(9, 4.8))
    sns.barplot(data=data, x="course", y="attendance_pct", hue="course", palette="deep", legend=False, ax=ax)
    ax.axhline(75, color="#c44e52", linestyle="--", linewidth=1.6, label="75% reference")
    ax.set(title="Average Attendance Comparison by Course", xlabel="Course", ylabel="Average attendance (%)", ylim=(0, 100))
    ax.tick_params(axis="x", rotation=15)
    ax.legend()
    fig.tight_layout()
    return fig
