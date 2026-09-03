# Q2. Prediction Changes When K Changes

import math

# Training Dataset
data = [
    {"Point": "A", "X": 1, "Y": 2, "Label": "Red"},
    {"Point": "B", "X": 2, "Y": 3, "Label": "Red"},
    {"Point": "C", "X": 3, "Y": 1, "Label": "Blue"},
    {"Point": "D", "X": 6, "Y": 5, "Label": "Blue"},
    {"Point": "E", "X": 7, "Y": 6, "Label": "Blue"}
]

# Accept Input
x = int(input("Enter X coordinate : "))
y = int(input("Enter Y coordinate : "))

# Calculate Distance
for point in data:

    distance = math.sqrt((point["X"] - x) ** 2 + (point["Y"] - y) ** 2)

    point["Distance"] = distance

# Sort Distance
data.sort(key=lambda point: point["Distance"])

print("\nPrediction Results")

# Check Prediction for K = 1, 3, 5
for k in [1, 3, 5]:

    nearest = data[:k]

    red = 0
    blue = 0

    for point in nearest:

        if point["Label"] == "Red":
            red = red + 1
        else:
            blue = blue + 1

    if red > blue:
        print("K =", k, "-> Red")
    else:
        print("K =", k, "-> Blue")