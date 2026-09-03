import math

def calculatedistance(X1,Y1,X2,Y2):

    return math.sqrt((X2 - X1)**2 + (Y2 - Y1)**2) 


def KNNclassifire():
    df =      [(1,2,"Red"),
               (2,3,"Red"),
               (3,1,"Blue"),
               (6,5,"Blue")]


    X = int(input("Enter the X coordinator : "))
    Y = int(input("Enter the Y coordinator : "))

    distance =[]

    for point in df:

        d = calculatedistance(X,Y,point[0],point[1])
        distance.append((d,point[2]))

    distance.sort()

    k = 3
    neighbour = distance[:k]

    red = 0
    blue = 0

    for item in neighbour:
        if item[1] == "Red":
            red +=1
        else:
            blue +=1

    if red > blue:
        print("predicted class = Red")
    else:
        print("Predicted class = Blue")


    print("\nNearest neighbours :")
    for item in neighbour:
        print(item)


def main():
    KNNclassifire()

if __name__=="__main__":
    main()

