#Q8.Visualize the Decision Tree
#Question:
#Visualize the Decision Tree using plot_tree.


import pandas as pd
import matplotlib.pyplot as plt

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.tree import plot_tree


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

    print("----------------------------------------")

    model = TrainModel(X_train, Y_train)

    print("----------------------------------------")
    print("Decision Tree Visualization")
    print("----------------------------------------")

    plt.figure(figsize=(15, 8))

    plot_tree(
        model,
        feature_names=X_train.columns,
        class_names=["Fail", "Pass"],
        filled=True
    )

    plt.show()


if __name__ == "__main__":
    main()