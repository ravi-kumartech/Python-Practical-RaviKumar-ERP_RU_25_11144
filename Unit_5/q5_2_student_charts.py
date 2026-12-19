# Name: Ravi Kumar
# Roll Number: ERP_RU_25_11144
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                # save files without needing a display
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# ---------- Dataset: 24 students x 5 subjects (reproducible) ----------
rng = np.random.default_rng(seed=42)
ability = rng.normal(loc=66, scale=17, size=(24, 1))          # each student's overall level
marks = np.clip(ability + rng.normal(0, 9, size=(24, 5)), 15, 100).round()
df = pd.DataFrame(marks, columns=SUBJECTS)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])

df["Total"] = df[SUBJECTS].sum(axis=1)
df["Percentage"] = df["Total"] / (len(SUBJECTS) * 100) * 100


def grade(p):
    if p >= 85:
        return "A"
    if p >= 70:
        return "B"
    if p >= 55:
        return "C"
    if p >= 40:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(os.path.join(BASE, "student_performance.csv"), index=False)

subject_avg = df[SUBJECTS].mean().round(2)
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()

print(df.round(2).to_string(index=False))
print("\nSubject averages:\n", subject_avg, sep="")
print("\nGrade distribution:\n", grade_counts.astype(int), sep="")

# ---------- (a) Bar chart ----------
fig, ax = plt.subplots(figsize=(8, 5))
colors = ["#4C78A8", "#F58518", "#54A24B", "#E45756", "#72B7B2"]
bars = ax.bar(subject_avg.index, subject_avg.values, color=colors, edgecolor="black",
              label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks (out of 100)")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_subject_averages.png"), dpi=300)
plt.close(fig)

# ---------- (b) Pie chart (largest slice exploded) ----------
fig, ax = plt.subplots(figsize=(9, 7))
explode = [0.12 if v == grade_counts.max() else 0 for v in grade_counts.values]
wedges, texts, autotexts = ax.pie(
    grade_counts.values, labels=[f"Grade {g}" for g in grade_counts.index],
    autopct="%1.1f%%", explode=explode, startangle=90, shadow=True,
    colors=["#54A24B", "#4C78A8", "#F2CF5B", "#F58518", "#E45756"][:len(grade_counts)])
ax.set_title("Grade Distribution (%)", fontsize=14, fontweight="bold")
ax.legend(wedges, [f"Grade {g}: {int(c)} student(s)" for g, c in grade_counts.items()],
          title="Grades", loc="center left", bbox_to_anchor=(1.0, 0.5))
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_grade_distribution.png"), dpi=300, bbox_inches="tight")
plt.close(fig)

# ---------- (c) Histogram ----------
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4C78A8", edgecolor="black", alpha=0.85,
        label="Students")
mean_pct = df["Percentage"].mean()
ax.axvline(mean_pct, color="red", linestyle="--", label=f"Mean = {mean_pct:.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Overall Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "hist_percentage_distribution.png"), dpi=300)
plt.close(fig)

print("\nSaved: bar_subject_averages.png, pie_grade_distribution.png, hist_percentage_distribution.png")
