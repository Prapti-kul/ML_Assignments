# Q10. Plot SleepHours against FinalResult. Does 
# sleeping more guarantee success? Explain.



import pandas as pd 
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

passed = df[df["FinalResult"] == 1] 
failed = df[df["FinalResult"] == 0]

plt.scatter(passed["SleepHours"], passed["FinalResult"], label="Pass") 
plt.scatter(failed["SleepHours"], failed["FinalResult"], label="Fail")

plt.title("SleepHours vs FinalResult") 
plt.xlabel("Sleep Hours") 
plt.ylabel("Final Result")

plt.legend()

plt.show()