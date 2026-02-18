import pandas as pd
import numpy as np

df = pd.read_csv("diabetes.csv")

df.head()

X = df.drop(columns=["Outcome"])
y = df['Outcome']

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.2,random_state=42)

from sklearn.preprocessing import StandardScaler

scale = StandardScaler()
X_trainScale = scale.fit_transform(X_train)
X_testScale = scale.transform(X_test)

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

model = LogisticRegression()
model.fit(X_trainScale,y_train)

pred = model.predict(X_testScale)
print("Accuracy:",accuracy_score(y_test, pred))

import pickle
pickle.dump(model, open("diabetes_model.pkl","wb"))