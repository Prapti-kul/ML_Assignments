# Q10. Plot Boxplot for English Marks

import pandas as pd
import matplotlib.pyplot as plt

df = pd.DataFrame({
    "Name": ["Alice", "Bob", "Charlie"],
    "English": [78, 80, 95]
})

# Boxplot
plt.boxplot(df["English"])

plt.title("Boxplot of English Marks")
plt.ylabel("Marks")
plt.grid(True)

plt.show()