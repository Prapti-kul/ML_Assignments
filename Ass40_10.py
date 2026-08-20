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

    model = DecisionTreeClassifier(max_depth=None,random_state=42)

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
        test_size=0.3,
        random_state=42
    )

    print("Dataset splitting completed successfully")

    print("----------------------------------------")

    model = TrainModel(X_train, Y_train)

    train_pred = model.predict(X_train)

    train_Accuracy = accuracy_score(Y_train,train_pred)
    print("train accuracy is:",train_Accuracy*100,"%")


    print("----------------------------------------")
    print("test accuracy")
    print("----------------------------------------")

    

    test_pred = model.predict(X_test)

    test_Accuracy = accuracy_score(Y_test,test_pred)

    print("test Accuracy :", test_Accuracy * 100, "%")

    print("----------------------------------------")
    if train_Accuracy == 1.0 and test_Accuracy < train_Accuracy:
        print("model is overfitting")
    else:
        print("model is performing well")

    print("-------------------------------------------")




if __name__ == "__main__":
    main()