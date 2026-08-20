# Q5. Calculate Accuracy Manually

# Question:

# Without using accuracy_score, manually calculate 
# the accuracy and verify whether it matches the 
# sklearn accuracy.

import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


def LoadData(filename):
    df = pd.read_csv(filename)
    print("Data loaded successfully")
    return df

def trainModel(X_train,Y_train):
    model = DecisionTreeClassifier(random_state=42)

    model.fit(X_train,Y_train)
    

    print("Model trained successfully")
    print("----------------------------------------------")
    return model

def main():
    print("----------------------------------------")
    df = LoadData("student_performance_ml.csv")
    print("----------------------------------------")
    print("Training model")
    print("----------------------------------------")

    X =df[["StudyHours",
            "Attendance",
            "PreviousScore",
            "AssignmentsCompleted",
            "SleepHours"]]
    Y = df["FinalResult"]

    X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)
    print("Dataset splitting completed successfully")
    

    model = trainModel(X_train,Y_train)

    Y_pred = model.predict(X_test)
    print("Predicted values:")
    print(Y_pred)

    print("Actual values:")
    print(Y_test.values)

    print("----------------------------------------")

    correct = 0

    for i in range(len(Y_test)):
        if Y_test.iloc[i] == Y_pred[i]:
            correct = correct +1

    manual_accuracy = correct/len(Y_test)

    print("Correct predations: ",correct)
    print("Total predictions: ",len(Y_test))

    print("Manual accuracy: ",manual_accuracy*100,"%")
    print("----------------------------------------")

    sklearn_accuracy = accuracy_score(Y_test,Y_pred)

    print("Sklearn accuracy : ",sklearn_accuracy*100,"%")

    print("----------------------------------------")

    if manual_accuracy==sklearn_accuracy:
        print("Both accuracies are same")
    else:
        print("Both accuracies are different")

    print("-----------------------------------------")




if __name__=="__main__":
    main()