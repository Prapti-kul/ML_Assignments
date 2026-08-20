from sklearn.tree import DecisionTreeClassifier
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt


border ="-"*40
##################################################################
print(border)
print("Q1:Create a Decision Tree Classifier and train it using the dataset.")
print(border)

df = pd.read_csv("student_performance_ml.csv")

X =df[["StudyHours","Attendance","PreviousScore","AssignmentsCompleted","SleepHours"]]

y = df["FinalResult"]

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2,random_state=42)

model = DecisionTreeClassifier()

model.fit(X_train,y_train)

print("Decision tree model training successfully")

print(border)
################################################################################

print(border)
print("Q2: Use the trained model to predict results for X_test and display predicted values along with actual values.")
print(border)

y_pred = model.predict(X_test)

print("Actual value:")
print(y_test.values)
print(border)
################################################################################

print(border)
print("Q3: Calculate model accuracy using accuracy_score and display the result in percentage format.")
print(border)

accuracy = accuracy_score(y_test,y_pred)

print(f"model accuracy:{accuracy*100:.2f}%")

print(border)
################################################################################

print(border)
print("Q4: Generate confusion matrix and display it using ConfusionMatrixDisplay.")
print(border)

cm = confusion_matrix(y_test, y_pred) 
print(cm) 
disp = ConfusionMatrixDisplay(confusion_matrix=cm) 
disp.plot() 
plt.title("Confusion Matrix") 
plt.show() 
print(border)
################################################################################

print(border) 
print("Q5: Calculate Training Accuracy and Testing Accuracy") 
print(border)

train_pred = model.predict(X_train) 

train_accuracy = accuracy_score(y_train, train_pred) 

test_accuracy = accuracy_score(y_test, y_pred) 

print(f"Training Accuracy : {train_accuracy * 100:.2f}%") 

print(f"Testing Accuracy : {test_accuracy * 100:.2f}%") 

if train_accuracy > test_accuracy: 
    print("Model may be overfitting") 
elif train_accuracy < test_accuracy: 
    print("Model may be underfitting") 
else: 
    print("Model is balanced") 

print(border)

################################################################################
print(border) 
print("Q6: Compare Decision Tree models with different max_depth values") 
print(border)

depths = [1, 3, None] 

for depth in depths: 

    model = DecisionTreeClassifier(max_depth=depth, random_state=42) 
    model.fit(X_train, y_train) 
    y_pred_depth = model.predict(X_test) 
    accuracy = accuracy_score(y_test, y_pred_depth) 
    print(f"max_depth = {depth} - Testing Accuracy = {accuracy * 100:.2f}%")

print(border)
################################################################################

print(border) 
print("Q7: Predict result for a new student") 
print(border) 

new_student = pd.DataFrame(
    { "StudyHours": [6], 
     "Attendance": [85], 
     "PreviousScore": [66], 
     "AssignmentsCompleted": [7], 
     "SleepHours": [7] })

result = model.predict(new_student) 

if result[0] == 1: 
    print("The student will Pass") 
else: 
    print("The student will Fail")

print(border)
################################################################################


