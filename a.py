import pandas as pd
data = pd.read_csv("health.csv")

features = data[["curage", "bp", "chol"]]
labels = data["output"]
from sklearn.model_selection import train_test_split
trainx,testx,trainlabel,testlabel=train_test_split(features,labels,test_size=0.2)
print(trainx)
print(testx)
print(trainlabel)
print(testlabel)