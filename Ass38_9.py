import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

passed = df[df["FinalResult"] == 1] 
failed = df[df["FinalResult"] == 0]

plt.scatter(passed["AssignmentsCompleted"], passed["FinalResult"], label="Pass") 
plt.scatter(failed["AssignmentsCompleted"], failed["FinalResult"], label="Fail")

plt.title("AssignmentsCompleted vs FinalResult") 
plt.xlabel("Assignments Completed") 
plt.ylabel("Final Result")

plt.legend()

plt.show()