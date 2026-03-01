import numpy as np
from sklearn.linear_model import LinearRegression
import joblib

days = np.array(range(1, 31)).reshape(-1, 1)
usage = np.array([5,6,7,8,6,7,9,10,8,7,6,5,9,8,7,6,5,4,6,7,8,9,10,8,7,6,5,4,6,7])

model = LinearRegression()
model.fit(days, usage)

joblib.dump(model, "energy_model.pkl")

print("Model trained and saved successfully!")