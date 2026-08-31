import pandas as pd

from sklearn.metrics import (confusion_matrix,
                             accuracy_score,
                            precision_score,
                            recall_score,
                            f1_score)

from sklearn.model_selection import train_test_split

from sklearn.tree import DecisionTreeClassifier

from sklearn.ensemble import (BaggingClassifier,
                              RandomForestClassifier,
                              AdaBoostClassifier,
                              VotingClassifier)


# ---------------------------------------
# Step 1 : Load Dataset
# ---------------------------------------

def loaddata():

    df = pd.read_csv("Fraudulent_Transaction_Detection.csv")
    print(df.head())
    return df

# ---------------------------------------
# Step 2 : Separate Features and Target
# ---------------------------------------
def sepretedata(df):
    X = df.drop("Fraud",axis =1)
    Y = df["Fraud"]

    X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)

    return  X_train,X_test,Y_train,Y_test

# ---------------------------------------
# Step 3 : create the Model
# ---------------------------------------
def createmodel():

    decision_tree = DecisionTreeClassifier(random_state=42)

    bagging = BaggingClassifier(estimator=DecisionTreeClassifier(),n_estimators=50,random_state=42)

    RandomForest = RandomForestClassifier(n_estimators=100,random_state=42)

    adaboost = AdaBoostClassifier(n_estimators=50,random_state=42)

    voting = VotingClassifier(estimators=[("DT",decision_tree),
                                          ("RF",RandomForest),
                                          ("ADA",adaboost),
                                          ],voting="hard")

    models = {
        "Decision tree":decision_tree,
        "Bagging classifier ":bagging,
        "Randomforest classifier ": RandomForest,
        "ADAboost classifier" : adaboost,
        "voting classifier ": voting

    }
    return models

# ---------------------------------------
# Step 4 : train the model
# ---------------------------------------

def trainmodel(models,X_train,X_test,Y_train,Y_test):

    Results =[]

    for name,model in models.items():

        model = model.fit(X_train,Y_train)

        Y_pred = model.predict(X_test)

        accuracy = accuracy_score(Y_test,Y_pred)

        precision = precision_score(Y_test,Y_pred)

        recall = recall_score(Y_test,Y_pred)
        f1 = f1_score(Y_test,Y_pred)

        print("----------------------------------------------------")
        print("Algorithm : ",name)
        print("----------------------------------------------------")
        print("accuracy :",accuracy)
        print("Precision :",precision)
        print("Recall : ",recall)
        print("F1 score : ",f1)
        print("confusion matrix:")
        print(confusion_matrix(Y_test,Y_pred))

        #store result
        Results.append([name,accuracy,precision,recall,f1])

    return Results

# ---------------------------------------
# Step 5 : Display Final Comparison Table
# ---------------------------------------

def display_result(results):

    comprision = pd.DataFrame(results,columns=["Algorithm",
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"])

    print("----------------------------------------------------")
    print("-----Final Comprision Table-------------------------")
    print("----------------------------------------------------")

    print(comprision)


def main():

    df = loaddata()

    X_train,X_test,Y_train,Y_test = sepretedata(df)

    models = createmodel()

    results = trainmodel(models,X_train,X_test,Y_train,Y_test)

    display_result(results)

if __name__=="__main__":
    main()
    