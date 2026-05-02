import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import pickle

# Load dataset
df = pd.read_csv("car_price_prediction_.csv")

# Feature Engineering
df['Car_Age'] = 2026 - df['Year']

# Drop unnecessary columns
df.drop(['Car ID', 'Year', 'Model'], axis=1, inplace=True)

# Convert categorical to numeric
df = pd.get_dummies(df)

# Split data
X = df.drop('Price', axis=1)
y = df['Price']

# Save feature names
feature_columns = X.columns

# Train model
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestRegressor()
model.fit(X_train, y_train)

# Save model + columns
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(feature_columns, open("columns.pkl", "wb"))

print("✅ Model + columns saved!")