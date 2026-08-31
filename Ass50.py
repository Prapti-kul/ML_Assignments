import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,confusion_matrix
from sklearn.tree import DecisionTreeClassifier


# --------------------------------------------------
# step 1 : Load Dataset
# --------------------------------------------------
def LoadData():

    df = pd.read_csv("breast_cancer.csv")
    print(df.head())
    return df

# --------------------------------------------------
# Function 2 : Check Missing Values
# --------------------------------------------------
def missingvalue(df):
    print("Missing Values:")
    print(df.isnull().sum())

# --------------------------------------------------
# Function 3 : Prepare Data
# --------------------------------------------------
  
def preparedata(df):

    X= df.drop("target",axis=1)
    Y= df["target"]

    return X,Y

# --------------------------------------------------
# Function 4 : Split Dataset
# --------------------------------------------------

def splitdata(X,Y):

    X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42,stratify=Y)

    return X_train,X_test,Y_train,Y_test

# --------------------------------------------------
# Function 5 : Create Model
# --------------------------------------------------
def createmodel():
    model = DecisionTreeClassifier(random_state=42)
    return model

# --------------------------------------------------
# Function 6 : Train and Evaluate Model
# --------------------------------------------------

def trainmodel(model,X_train,X_test,Y_train,Y_test):

    model = model.fit(X_train,Y_train)

    Y_pred = model.predict(X_test)

    accuracy=accuracy_score(Y_test,Y_pred)
    print("Accuracy :",accuracy)

    print("confusion matrix:",confusion_matrix(Y_test,Y_pred))
    
# --------------------------------------------------
# Main Function
# --------------------------------------------------


def main():
    df = LoadData()

    missingvalue(df)

    X,Y=preparedata(df)

    X_train, X_test, Y_train, Y_test=splitdata(X,Y)

    model = createmodel()

    trainmodel(model,X_train, X_test, Y_train, Y_test)

if __name__=="__main__":
    main()