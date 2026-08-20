# Q4. Predict Results for 5 New Students

# Question:

# Create a new DataFrame with details of 5 new students. 
# Use the trained model to predict their results 
# and display the predictions clearly.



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

    y_pred = model.predict(X_test)

    Full_accuracy = accuracy_score(Y_test,y_pred)
    print("Full accuracy :",Full_accuracy*100,"%")
    print("Model trained successfully")

    print("----------------------------------------")
    print("New students")
    print("----------------------------------------")


    new_students = pd.DataFrame({
        "StudyHours": [5, 7, 8, 4, 6],
        "Attendance": [75, 90, 95, 65, 85],
        "PreviousScore": [55, 70, 80, 45, 65],
        "AssignmentsCompleted": [5, 8, 9, 4, 7],
        "SleepHours": [6, 8, 7, 5, 8]})

    print(new_students)

    print("----------------------------------------")
    print("Predictions")
    print("----------------------------------------")

    prediction = model.predict(new_students)

    for i in range(len(prediction)):

        if prediction[i]==1:
            print("student",i+1,":Pass")
        else:
            print("Student", i + 1, ": Fail")

    print("----------------------------------------")


if __name__=="__main__":
    main()