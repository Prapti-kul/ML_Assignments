# Q4. Using value_counts(), display:

# Count of Pass and Fail students

# Percentage of Pass and Fail students

import pandas as pd

df = pd.read_csv("student_performance_ml.csv")

counts = df["FinalResult"].value_counts()

percentage = df["FinalResult"].value_counts(normalize=True)*100

print("Count of Pass/Fail students")
print(counts)

print("Percentage of pass/fail students: ")
print(percentage)

