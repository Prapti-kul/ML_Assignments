# Q7. Compare Different random_state Values
# Question:
#Train the model using random_state = 0, 10, and 42. 
#Compare the accuracy for all three. Which gives 
#the best result?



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

    random_values = [0, 10, 42]

    for value in random_values:

        print("Random State:", value)

        X_train, X_test, Y_train, Y_test = train_test_split(
            X,
            Y,
            test_size=0.2,
            random_state=value
        )

        model = DecisionTreeClassifier(random_state=value)

        model.fit(X_train, Y_train)

        Y_pred = model.predict(X_test)

        accuracy = accuracy_score(Y_test, Y_pred)

        print("Accuracy:", accuracy * 100, "%")

        print("----------------------------------------")


if __name__ == "__main__":
    main()