"""
Generate a synthetic dataset for research.

Research Topic:
Impact of Study Habits on Academic Performance
"""

import pandas as pd
import numpy as np

np.random.seed(42)

number_of_students = 200

student_ids = np.arange(1, number_of_students + 1)

ages = np.random.randint(18, 26, number_of_students)

genders = np.random.choice(
    ["Male", "Female"],
    number_of_students
)

study_hours = np.random.randint(
    1,
    10,
    number_of_students
)

sleep_hours = np.random.randint(
    4,
    10,
    number_of_students
)

attendance = np.random.randint(
    60,
    100,
    number_of_students
)

marks = (
    study_hours * 6
    + attendance * 0.4
    + sleep_hours * 2
    + np.random.normal(0, 5, number_of_students)
)

marks = np.clip(marks, 35, 100)

dataset = pd.DataFrame({

    "Student_ID": student_ids,

    "Age": ages,

    "Gender": genders,

    "Study_Hours": study_hours,

    "Sleep_Hours": sleep_hours,

    "Attendance": attendance,

    "Marks": marks.round(2)

})

dataset.to_csv("Day_19/data/sample_data.csv", index=False)

print("=" * 50)
print("Dataset Generated Successfully")
print("=" * 50)
print(dataset.head())
print()
print("Shape :", dataset.shape)
print()
print("Saved to:")
print("Day_19/data/sample_data.csv")