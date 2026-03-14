import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.linear_model import LinearRegression

# Load dataset
df = pd.read_csv("laptop_data[1].csv")

# Drop unwanted column
df = df.drop('Unnamed: 0', axis=1)

# Remove duplicates
df = df.drop_duplicates()

# One hot encoding for categorical columns
df = pd.get_dummies(df)

# Split features and target
X = df.drop("Price", axis=1)
y = df["Price"]

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model
pickle.dump(model, open("laptop_model.pkl", "wb"))

# Save column order
pickle.dump(X.columns, open("columns.pkl", "wb"))

print("Model trained and saved successfully")