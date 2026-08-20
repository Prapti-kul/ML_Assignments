#Train a Decision Tree model and display the importance of each feature using 
#model.feature_importances_. Identify the most important and least important
#feature




import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split


def LoadData(filename):
    df = pd.read_csv(filename)
    print("Data loaded successfully")
    return df

def splitdata(df):
    X =df[["StudyHours",
            "Attendance",
            "PreviousScore",
            "AssignmentsCompleted",
            "SleepHours"]]
    Y = df["FinalResult"]

    X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)
    print("Dataset splitting completed successfully")

    return X_train, X_test, Y_train, Y_test

def trainModel(X_train,Y_train):
    model = DecisionTreeClassifier(random_state=42)

    model = model.fit(X_train,Y_train)

    print("Model trained successfully")
    return model

def FeatureImportance(model,X_train):
    importance = model.feature_importances_

    print("Feature importance")

    for i in range(len(X_train.columns)):
        print(X_train.columns[i],":",importance[i])

    print("Most important features:",
          X_train.columns[importance.argmax()])

    print("Least important features:",
          X_train.columns[importance.argmin()])
        

def main():
    print("----------------------------------------")
    df = LoadData("student_performance_ml.csv")

    print("----------------------------------------")
    X_train, X_test, Y_train, Y_test=splitdata(df)

    print("----------------------------------------")
    model = trainModel(X_train,Y_train)

    print("----------------------------------------")
    FeatureImportance(model,X_train)
    print("----------------------------------------")

if __name__=="__main__":
    main()