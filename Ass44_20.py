# Q20. Plot a Boxplot for English Marks

import pandas as pd
import matplotlib.pyplot as plt

# Create Dataset
data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "English": [78, 80, 95]
}

df = pd.DataFrame(data)

# Boxplot
plt.boxplot(df["English"])

plt.title("Boxplot of English Marks")
plt.ylabel("Marks")
plt.grid(True)

plt.show()