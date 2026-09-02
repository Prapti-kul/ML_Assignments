# Q8 : Calculate TP, TN, FP and FN

from sklearn.metrics import confusion_matrix

actual = [1,1,1,1,0,0,0,0]
predicted = [1,1,0,1,0,1,0,0]

cm = confusion_matrix(actual, predicted)

TN = cm[0][0]
FP = cm[0][1]
FN = cm[1][0]
TP = cm[1][1]

print("True Positive (TP):", TP)
print("True Negative (TN):", TN)
print("False Positive (FP):", FP)
print("False Negative (FN):", FN)