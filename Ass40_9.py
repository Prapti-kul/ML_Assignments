# Q9. Create a new column PerformanceIndex
# PerformanceIndex = (StudyHours * 2) + Attendance
# Train the model including this new feature.
# Compare the new accuracy with the previous accuracy.

import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


def LoadData(filename):

    df = pd.read_csv(filename)

    print("Data loaded successfully")

    return df


def TrainModel(X_train, Y_train):

    model = DecisionTreeClassifier(random_state=42)

    model.fit(X_train, Y_train)

    print("Model trained successfully")

    return model


def main():

    print("----------------------------------------")

    df = LoadData("student_performance_ml.csv")

    print("----------------------------------------")
    print("Previous Model Accuracy")
    print("----------------------------------------")

    X = df[["StudyHours",
            "Attendance",
            "PreviousScore",
            "AssignmentsCompleted",
            "SleepHours"]]

    Y = df["FinalResult"]

    X_train, X_test, Y_train, Y_test = train_test_split(
        X,
        Y,
        test_size=0.2,
        random_state=42
    )

    print("Dataset splitting completed successfully")

    model = TrainModel(X_train, Y_train)

    Y_pred = model.predict(X_test)

    previous_accuracy = accuracy_score(Y_test, Y_pred)

    print("Previous Accuracy :", previous_accuracy * 100, "%")

    print("----------------------------------------")
    print("Create PerformanceIndex")
    print("----------------------------------------")

    df["PerformanceIndex"] = (df["StudyHours"] * 2) + df["Attendance"]

    print(df[["StudyHours", "Attendance", "PerformanceIndex"]].head())

    print("----------------------------------------")
    print("New Model Accuracy")
    print("----------------------------------------")

    X = df[["StudyHours",
            "Attendance",
            "PreviousScore",
            "AssignmentsCompleted",
            "SleepHours",
            "PerformanceIndex"]]

    Y = df["FinalResult"]

    X_train, X_test, Y_train, Y_test = train_test_split(
        X,
        Y,
        test_size=0.2,
        random_state=42
    )

    print("Dataset splitting completed successfully")

    model = TrainModel(X_train, Y_train)

    Y_pred = model.predict(X_test)

    new_accuracy = accuracy_score(Y_test, Y_pred)

    print("New Accuracy :", new_accuracy * 100, "%")

    print("----------------------------------------")

    if new_accuracy > previous_accuracy:
        print("Accuracy improved")

    elif new_accuracy == previous_accuracy:
        print("Accuracy remained the same")

    else:
        print("Accuracy decreased")

    print("----------------------------------------")


if __name__ == "__main__":
    main()