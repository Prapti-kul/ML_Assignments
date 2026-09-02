# Q3 : Feature Scaling using StandardScaler

import pandas as pd
from sklearn.preprocessing import StandardScaler

data =[[25, 20000],
    [30, 40000],
    [35, 80000]]

df = pd.DataFrame(data,columns=["Age","Income"])

print("Original dataset")
print(df)

scaler = StandardScaler()

scaled_data = scaler.fit_transform(df)

scaled_df = pd.DataFrame(scaled_data,columns=["Age", "Income"])

print("Scaked dataset")
print(scaled_df)