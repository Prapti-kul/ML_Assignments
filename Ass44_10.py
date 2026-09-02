# Q10. Scatter Plot of Math vs Science Marks

import pandas as pd
import matplotlib.pyplot as plt

# Create Dataset
data = {
    "Name": ["Amit", "Sagar", "Pooja"],
    "Math": [85, 90, 78],
    "Science": [92, 88, 80]
}

df = pd.DataFrame(data)

# Scatter Plot
plt.scatter(df["Math"], df["Science"])

plt.title("Math vs Science Marks")
plt.xlabel("Math Marks")
plt.ylabel("Science Marks")

plt.grid(True)

plt.show()