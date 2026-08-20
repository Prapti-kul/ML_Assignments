# Q3. Calculate:

# Average StudyHours

# Average Attendance

# Maximum PreviousScore

# Minimum SleepHours

import pandas as pd

df = pd.read_csv("student_performance_ml.csv")

avg_study = df["StudyHours"].mean()
avg_Attendance = df["Attendance"].mean()
Max_prevscore = df["PreviousScore"].max()
Min_sleep = df["SleepHours"].min()

print("The Avarage study hours are : ",avg_study)
print("The avarage Attendance is: ",avg_Attendance)
print("the Maximum periviousscores are :",Max_prevscore)
print("the minimun sleep hours are: ",Min_sleep)



