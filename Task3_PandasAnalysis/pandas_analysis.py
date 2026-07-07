# ==========================================
# Alfido Tech Internship - Pandas Task
# Name: Keerthana V
# ==========================================

import pandas as pd

# -------------------------------
# Load CSV dataset
# -------------------------------
df = pd.read_csv("students.csv")

print("Original Dataset")
print(df)

# -------------------------------
# Inspect dataset
# -------------------------------
print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

# -------------------------------
# Clean missing data
# Replace missing marks with average marks
# -------------------------------
average_marks = df["Marks"].mean()
df["Marks"] = df["Marks"].fillna(average_marks)

print("\nDataset After Cleaning")
print(df)

# -------------------------------
# Filter students with marks >= 80
# -------------------------------
print("\nStudents Scoring 80 or Above")
high_marks = df[df["Marks"] >= 80]
print(high_marks)

# -------------------------------
# Group by Department
# Find average marks
# -------------------------------
print("\nAverage Marks by Department")
group = df.groupby("Department")["Marks"].mean()
print(group)

# -------------------------------
# Overall Statistics
# -------------------------------
print("\nHighest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())
print("Average Marks:", round(df["Marks"].mean(),2))