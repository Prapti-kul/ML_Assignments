# Q6. Plot a histogram of StudyHours and explain
#  what the distribution tells you.

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_performance_ml.csv")

#for histogram

plt.hist(df["StudyHours"],bins=5,edgecolor="black",rwidth=0.9)

#labels and title

plt.title("Histogram of StudyHours")
plt.xlabel("Study Hours")
plt.ylabel("Number of students")

plt.show()