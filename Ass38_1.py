# #Q1. Load the file student_performance_ml.csv using pandas and display:

# First 5 records

# Last 5 records

# Total number of rows and columns

# List of column names

# Data types of each column

import pandas as pd

df = pd.read_csv("student_performance_ml.csv")

print("First 5 rows: ")
print(df.head())

print("last 5 rows: ")
print(df.tail())

print("Total number of rows: ")
print(df.shape)

print("List of columns names: ")
print(df.columns)

print("Data type of each column: ")
print(df.dtypes)