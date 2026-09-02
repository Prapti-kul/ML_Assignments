#Q4. Python Program to Calculate Euclidean Distance Before and After Feature Scaling


from sklearn.preprocessing import StandardScaler
from math import dist

point1 =[25,20000]
point2 =[35,80000]

before = dist(point1,point2)

print("Distance before scaling : ",before)

data = [point1,point2]

scaler = StandardScaler()
scaled_data= scaler.fit_transform(data)

after = dist(scaled_data[0],scaled_data[1])
print("Distance after scaling:",after)