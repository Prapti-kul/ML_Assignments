#Remove the column SleepHours from the dataset, 
# train the model again, and compare the new accuracy 
# with the previous accuracy. Does removing this 
# feature affect performance?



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

    model = model.fit(X_train,Y_train)
    

    print("Model trained successfully")
    print("----------------------------------------------")
    return model

def EvaluateModel(model,X_test,Y_test):

    Y_pred = model.predict(X_test)

    accuracy = accuracy_score(Y_test,Y_pred)

    print("New accuracy:",accuracy*100,"%")

    return accuracy
        

def main():
    print("----------------------------------------")
    df = LoadData("student_performance_ml.csv")
    print("----------------------------------------")
    print("Previous model")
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
    y_pred = model.predict(X_test)
    previous_accuracy = accuracy_score(Y_test,y_pred)
    print("previous accuracy :",previous_accuracy*100,"%")

    print("----------------------------------------")
    print("New model accuracy without SleepHours")
    print("----------------------------------------")

    df = df.drop("SleepHours",axis=1)
    X=df[["StudyHours",
            "Attendance",
            "PreviousScore",
            "AssignmentsCompleted"]]

    Y=df["FinalResult"]

    X_train, X_test, Y_train, Y_test = train_test_split(
        X, Y, test_size=0.2, random_state=42)

    model = trainModel(X_train, Y_train)

    Y_pred = model.predict(X_test)

    new_accuracy = accuracy_score(Y_test, Y_pred)

    print("New Accuracy :",
          new_accuracy * 100, "%")

    print("----------------------------------------")

    if previous_accuracy==new_accuracy:
        print("Removing SleepHours did not affect performance")
    elif new_accuracy > previous_accuracy:
        print("Accuracy improved after removing SleepHours")
    else:
        print("Accuracy decreased after removing SleepHours")

if __name__=="__main__":
    main()