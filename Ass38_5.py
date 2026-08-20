# Q5. Display all students whose StudyHours 
# are greater than 6 and Attendance is greater 
# than 85.


import pandas as pd

df = pd.read_csv("student_performance_ml.csv")

display =df[(df["StudyHours"]>6) & (df["Attendance"]>85)]

print("Students with StudyHours > 6 and Attendance > 85:")

print(display)