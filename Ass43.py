import pandas as pd

from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# -------------------------------------------------
# Step 1 : Load Data
# -------------------------------------------------

def LoadData():

    df = pd.read_csv("PlayPredictor.csv")

    print("Data Loaded Successfully")
    print(df.head())

    return df


# -------------------------------------------------
# Step 2 : Clean, Prepare and Manipulate Data
# -------------------------------------------------

def PrepareData(df):

    weather_encoder = LabelEncoder()
    temp_encoder = LabelEncoder()
    play_encoder = LabelEncoder()

    # Convert text into numbers
    df["Whether"] = weather_encoder.fit_transform(df["Whether"])
    df["Temperature"] = temp_encoder.fit_transform(df["Temperature"])
    df["Play"] = play_encoder.fit_transform(df["Play"])

    X = df[["Whether", "Temperature"]]
    Y = df["Play"]

    print("Data Preparation Completed")

    return X, Y, weather_encoder, temp_encoder, play_encoder


# -------------------------------------------------
# Step 3 : Train Data
# -------------------------------------------------

def SplitData(X, Y):

    X_train, X_test, Y_train, Y_test = train_test_split(
        X,
        Y,
        test_size=0.2,
        random_state=42
    )

    print("Dataset Split Successfully")

    return X_train, X_test, Y_train, Y_test


# -------------------------------------------------
# Create Model
# -------------------------------------------------

def CreateModel():

    model = KNeighborsClassifier(n_neighbors=3)

    return model


# -------------------------------------------------
# Train Model and Calculate Accuracy
# -------------------------------------------------

def TrainModel(model, X_train, X_test, Y_train, Y_test):

    model.fit(X_train, Y_train)

    print("Model Trained Successfully")

    Y_pred = model.predict(X_test)

    accuracy = accuracy_score(Y_test, Y_pred)

    print("Accuracy :", accuracy * 100, "%")

    return model


# -------------------------------------------------
# Step 4 : Test New Data
# -------------------------------------------------

def TestModel(model, weather_encoder, temp_encoder, play_encoder):

    weather = input("Enter Weather (Sunny/Rainy/Overcast): ")
    temperature = input("Enter Temperature (Hot/Mild/Cool): ")

    weather_value = weather_encoder.transform([weather])[0]
    temp_value = temp_encoder.transform([temperature])[0]

    prediction = model.predict([[weather_value, temp_value]])

    result = play_encoder.inverse_transform(prediction)

    print("Prediction :", result[0])


# -------------------------------------------------
# Step 5 : Check Accuracy for Different K Values
# -------------------------------------------------

def CheckAccuracy(X_train, X_test, Y_train, Y_test):

    print("----------------------------------------")
    print("Accuracy for Different K Values")
    print("----------------------------------------")

    for k in [1, 3, 5]:

        model = KNeighborsClassifier(n_neighbors=k)

        model.fit(X_train, Y_train)

        Y_pred = model.predict(X_test)

        accuracy = accuracy_score(Y_test, Y_pred)

        print("K =", k, "Accuracy =", accuracy * 100, "%")


# -------------------------------------------------
# Main Function
# -------------------------------------------------

def main():

    print("----------------------------------------")
    print("Step 1 : Get Data")
    print("----------------------------------------")

    df = LoadData()

    print("----------------------------------------")
    print("Step 2 : Clean, Prepare and Manipulate Data")
    print("----------------------------------------")

    X, Y, weather_encoder, temp_encoder, play_encoder = PrepareData(df)

    print("----------------------------------------")
    print("Step 3 : Train Data")
    print("----------------------------------------")

    X_train, X_test, Y_train, Y_test = SplitData(X, Y)

    model = CreateModel()

    model = TrainModel(model, X_train, X_test, Y_train, Y_test)

    print("----------------------------------------")
    print("Step 4 : Test Data")
    print("----------------------------------------")

    TestModel(model, weather_encoder, temp_encoder, play_encoder)

    print("----------------------------------------")
    print("Step 5 : Calculate Accuracy")
    print("----------------------------------------")

    CheckAccuracy(X_train, X_test, Y_train, Y_test)


if __name__ == "__main__":
    main()