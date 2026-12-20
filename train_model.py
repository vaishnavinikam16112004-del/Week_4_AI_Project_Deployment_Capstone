"""Preprocess data, train a regression model, evaluate it, and serialize it."""
from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import numpy as np

DATA = Path("data/house_prices.csv")
MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
target = "price_lakh"
X = df.drop(columns=[target])
y = df[target]

numeric = ["area_sqft", "bedrooms", "bathrooms", "age_years"]
categorical = ["location"]
preprocessor = ColumnTransformer([
    ("num", Pipeline([("imputer", SimpleImputer(strategy="median")),
                      ("scaler", StandardScaler())]), numeric),
    ("cat", Pipeline([("imputer", SimpleImputer(strategy="most_frequent")),
                      ("encoder", OneHotEncoder(handle_unknown="ignore"))]), categorical)
])
pipeline = Pipeline([
    ("preprocess", preprocessor),
    ("regressor", RandomForestRegressor(n_estimators=180, random_state=42))
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
pipeline.fit(X_train, y_train)
pred = pipeline.predict(X_test)
print("Model evaluation (test set)")
print(f"MAE : {mean_absolute_error(y_test, pred):.2f} lakh")
print(f"RMSE: {np.sqrt(mean_squared_error(y_test, pred)):.2f} lakh")
print(f"R²  : {r2_score(y_test, pred):.3f}")

joblib.dump(pipeline, MODEL_DIR / "house_price_model.joblib")
print(f"Saved model to {MODEL_DIR / 'house_price_model.joblib'}")
