import pandas as pd

from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split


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

    Y_pred = model.predict(X_test)

    print("----------------------------------------")
    print("Actual and Predicted Values")
    print("----------------------------------------")

    for i in range(len(Y_test)):

        print("Student:", i + 1)
        print("Actual:", Y_test.iloc[i])
        print("Predicted:", Y_pred[i])
        print("----------------------------------------")

    print("Misclassified Students")
    print("----------------------------------------")

    count = 0

    for i in range(len(Y_test)):

        if Y_test.iloc[i] != Y_pred[i]:

            print("Student:", i + 1)
            print("Actual:", Y_test.iloc[i])
            print("Predicted:", Y_pred[i])
            print("----------------------------------------")

            count = count + 1

    if count == 0:

        print("No misclassified students")

    else:

        print("Total Misclassified Students:", count)


if __name__ == "__main__":
    main()