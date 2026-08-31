# Assignment 55 : Customer Loan Approval Using Voting Classification

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import VotingClassifier
from sklearn.pipeline import Pipeline


# --------------------------------------------------
# Function 1 : Load Dataset
# --------------------------------------------------

def LoadData():

    df = pd.read_csv("Customer_Loan_Approval.csv")

    print("Dataset Preview")
    print(df.head())

    return df


# --------------------------------------------------
# Function 2 : Check Missing Values
# --------------------------------------------------

def CheckMissing(df):

    print("\nMissing Values :")
    print(df.isnull().sum())


# --------------------------------------------------
# Function 3 : Prepare Input and Output Data
# --------------------------------------------------

def prepare_data(df):

    X = df.drop("LoanApproved", axis=1)
    Y = df["LoanApproved"]

    return X, Y


# --------------------------------------------------
# Function 4 : Split Dataset
# --------------------------------------------------

def splitData(X, Y):

    X_train, X_test, Y_train, Y_test = train_test_split(
        X,
        Y,
        test_size=0.20,
        random_state=42,
        stratify=Y
    )

    return X_train, X_test, Y_train, Y_test


# --------------------------------------------------
# Function 5 : Create Models
# --------------------------------------------------

def createModel():

    # Logistic Regression
    logistic = Pipeline([
        ("scaler", StandardScaler()),
        ("lr", LogisticRegression())
    ])

    # Decision Tree
    decision_tree = DecisionTreeClassifier(random_state=42)

    # KNN
    knn = Pipeline([
        ("scaler", StandardScaler()),
        ("knn", KNeighborsClassifier())
    ])

    # Hard Voting Classifier
    hard_voting = VotingClassifier(
        estimators=[
            ("LR", logistic),
            ("DT", decision_tree),
            ("KNN", knn)
        ],
        voting="hard"
    )

    # Soft Voting Classifier
    soft_voting = VotingClassifier(
        estimators=[
            ("LR", logistic),
            ("DT", decision_tree),
            ("KNN", knn)
        ],
        voting="soft"
    )

    models = {
        "Logistic Regression": logistic,
        "Decision Tree": decision_tree,
        "KNN": knn,
        "Hard Voting": hard_voting,
        "Soft Voting": soft_voting
    }

    return models


# --------------------------------------------------
# Function 6 : Train and Evaluate Models
# --------------------------------------------------

def evaluate_model(models, X_train, X_test, Y_train, Y_test):

    result = []

    for name, model in models.items():

        # Train Model
        model.fit(X_train, Y_train)

        # Prediction
        Y_pred = model.predict(X_test)

        # Accuracy
        accuracy = accuracy_score(Y_test, Y_pred)

        print("\n----------------------------------------")
        print("Model :", name)
        print("Accuracy :", round(accuracy, 4))
        print("----------------------------------------")

        # Store Result
        result.append([name, round(accuracy, 4)])

    return result


# --------------------------------------------------
# Function 7 : Display Final Comparison Table
# --------------------------------------------------

def display_result(result):

    comparison = pd.DataFrame(
        result,
        columns=["Model", "Accuracy"]
    )

    print("\n========================================")
    print("FINAL COMPARISON TABLE")
    print("========================================")
    print(comparison)


# --------------------------------------------------
# Main Function
# --------------------------------------------------

def main():

    # Load Dataset
    df = LoadData()

    # Check Missing Values
    CheckMissing(df)

    # Prepare Data
    X, Y = prepare_data(df)

    # Split Dataset
    X_train, X_test, Y_train, Y_test = splitData(X, Y)

    # Create Models
    models = createModel()

    # Train and Evaluate
    result = evaluate_model(
        models,
        X_train,
        X_test,
        Y_train,
        Y_test
    )

    # Display Final Result
    display_result(result)


# --------------------------------------------------
# Program Starts Here
# --------------------------------------------------

if __name__ == "__main__":
    main()