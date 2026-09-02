import pandas as pd

from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


def LoadData():

    df = pd.read_csv("Advertising (1).csv")

    print("Dataset Loaded Successfully")
    print(df.head())
    return df

def preparedata(df):

    X = df.drop("sales",axis=1)
    Y = df["sales"]
    return X,Y

def splitdata(X,Y):

    X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)

    print("Dataset Split Successfully")

    return X_train,X_test,Y_train,Y_test 

def createModel():
    model = LinearRegression()
    return model

def Trainmodel(model,X_train,Y_train ):

    print("Model Trained Successfully")

    model = model.fit(X_train,Y_train)
    return model

def Testmodel(model,X_test):

    Y_pred = model.predict(X_test)
    return Y_pred

def displayresult(Y_test,Y_pred):
    result = pd.DataFrame({
        "Actual sales":Y_test.values,
        "Predicted sales":Y_pred

    })

    print(result.head(10))



def main():

    print("----------------------------------------")
    print("Step 1 : Get Data")
    print("----------------------------------------")

    df = LoadData()

    print("----------------------------------------")
    print("Step 2 : Clean, Prepare and Manipulate Data")
    print("----------------------------------------")

    X ,Y =preparedata(df)

    X_train,X_test,Y_train,Y_test = splitdata(X,Y)

    print("----------------------------------------")
    print("Step 3 : Train Data")
    print("----------------------------------------")
    model = createModel()

    model = Trainmodel(model,X_train,Y_train)
    print("----------------------------------------")
    print("Step 4 : Test Data")
    print("----------------------------------------")

    Y_pred = Testmodel(model,X_test)

    print("----------------------------------------")
    print("Step 5 : Display Predicted Values")
    print("----------------------------------------")

    displayresult(Y_test,Y_pred)


if __name__=="__main__":
    main()







