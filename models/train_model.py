import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import (
    RandomForestRegressor,
    GradientBoostingRegressor
)
from sklearn.linear_model import LinearRegression
from sklearn.svm import SVR

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ==========================
# LOAD DATASET
# ==========================

DATASET_PATH = "dataset/pupil_dataset.csv"

try:
    df = pd.read_csv(DATASET_PATH)

except Exception as e:
    print("Error loading dataset:")
    print(e)
    exit()

print("\nDataset Shape:")
print(df.shape)

print("\nColumns Found:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

# ==========================
# VALIDATE TARGET COLUMN
# ==========================

possible_targets = [
    "HeartRate",
    "Heart Rate",
    "heart_rate",
    "HR"
]

target_column = None

for col in possible_targets:
    if col in df.columns:
        target_column = col
        break

if target_column is None:

    print("\nERROR:")
    print("Heart Rate column not found.")

    print("\nAvailable Columns:")
    print(df.columns.tolist())

    exit()

print(f"\nUsing Target Column: {target_column}")

# ==========================
# PREPARE DATA
# ==========================

X = df.drop(columns=[target_column])

y = df[target_column]

# Remove missing values

X = X.fillna(0)

# ==========================
# TRAIN TEST SPLIT
# ==========================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# ==========================
# MODELS
# ==========================

models = {

    "Linear Regression":
    LinearRegression(),

    "Random Forest":
    RandomForestRegressor(
        n_estimators=100,
        random_state=42
    ),

    "Gradient Boosting":
    GradientBoostingRegressor(
        random_state=42
    ),

    "SVR":
    SVR()
}

best_model = None
best_score = -999

# ==========================
# TRAIN MODELS
# ==========================

print("\nTraining Models...\n")

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    mae = mean_absolute_error(
        y_test,
        predictions
    )

    rmse = mean_squared_error(
        y_test,
        predictions
    ) ** 0.5

    r2 = r2_score(
        y_test,
        predictions
    )

    print("=" * 50)
    print(name)
    print("MAE :", round(mae, 4))
    print("RMSE:", round(rmse, 4))
    print("R²  :", round(r2, 4))

    if r2 > best_score:
        best_score = r2
        best_model = model

# ==========================
# SAVE BEST MODEL
# ==========================

joblib.dump(
    best_model,
    "models/model.pkl"
)

print("\nBest Model Saved Successfully")
print("Location: models/model.pkl")