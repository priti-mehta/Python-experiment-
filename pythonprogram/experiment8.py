# Experiment 8: Data Cleaning and EDA

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Upload and read dataset
df = pd.read_csv("experiment_8_student_performance.csv")

# Handle missing values
for col in df.select_dtypes(include=np.number):
    df[col].fillna(df[col].median(), inplace=True)

for col in df.select_dtypes(include="object"):
    df[col].fillna(df[col].mode()[0], inplace=True)

# Remove duplicates
df.drop_duplicates(inplace=True)

# Average score and performance category
df["Average_Score"] = df[["Assignment_Score", "Exam_Score"]].mean(axis=1)

df["Performance"] = pd.cut(
    df["Average_Score"],
    bins=[-1, 50, 70, 85, 100],
    labels=["Needs Improvement", "Average", "Good", "Excellent"]
)

# Statistics
print(df.describe())
print(df.groupby("Department")["Exam_Score"].mean())
print(df["Performance"].value_counts())

# Graph 1: Department-wise average exam score
df.groupby("Department")["Exam_Score"].mean().plot(
    kind="bar", color="skyblue"
)
plt.title("Department-wise Average Exam Score")
plt.show()

# Graph 2: Performance distribution
df["Performance"].value_counts().plot(
    kind="bar", color="orange"
)
plt.title("Student Performance Distribution")
plt.show()

print("EDA Completed Successfully")