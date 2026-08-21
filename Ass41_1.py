import pandas as pd
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt


class wineclassifier:

    def __init__(self):
        self.border ="-"*50

        print(self.border)
        print("Step 1 : Get Data")
        print(self.border)

    def Getdata(self,filename):
        self.df = pd.read_csv(filename)

        print(self.df.head())
        print(self.border)

    def preparedata(self):

        print(self.border)
        print("Step 2 : Clean, Prepare and Manipulate Data")
        print(self.border)

        self.df.dropna(inplace=True)

        X=self.df.drop(columns=["Class"])

        Y =self.df["Class"]

        X_train,X_test,Y_train,Y_test = train_test_split(X,Y,test_size=0.2,random_state=42)

        scaler = StandardScaler()

        self.X_train = scaler.fit_transform(X_train)
        self.X_test = scaler.transform(X_test)

        self.Y_train = Y_train
        self.Y_test = Y_test

        print("Data prepration is completed")

        print(self.border)

    def Traindata(self):

        print(self.border)
        print("Step 3 : Train Data")
        print(self.border)

        self.model = KNeighborsClassifier(n_neighbors=5)

        self.model.fit(self.X_train,self.Y_train)

        print("model trained successfully")
        print(self.border)

    def TestData(self):

        print(self.border)
        print("Step 4 : Test Data")
        print(self.border)

        self.Y_pred = self.model.predict(self.X_test)

        print("Predicted Values :")
        print(self.Y_pred)

    def calculateaccuracy(self):

        print(self.border)
        print("Step 5 : Calculate Accuracy")
        print(self.border)

        accuracy = accuracy_score(self.Y_test,self.Y_pred)

        print(f"Accuracy:{accuracy*100:2f}%")

obj = wineclassifier()

obj.Getdata("WinePredictor.csv")
obj.preparedata()
obj.Traindata()
obj.TestData()
obj.calculateaccuracy()



