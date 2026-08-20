# Q2. Write a program to:

# Display total number of students

# Count how many students Passed (FinalResult = 1)

# Count how many students Failed (FinalResult = 0)



import pandas as pd

df = pd.read_csv("student_performance_ml.csv")

Total = len(df)

Passed = (df["FinalResult"]==1).sum()

Failed = (df["FinalResult"]==0).sum()

print("Total students are: ",Total)
print("Number of Passed students: ",Passed)
print("Number of Failed students: ",Failed)