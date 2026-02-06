import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

# Load dataset
sheet_url = "https://docs.google.com/spreadsheets/d/1aeC4CxWJhT0FJI-vOK5lC621B5JcPpaJvndPQwsj_6U/export?format=csv"
data = pd.read_csv(sheet_url)

data.columns = data.columns.str.strip()
data = data.dropna()

TARGET_COLUMN = "Stages"

# Separate features and label
X = data.drop(TARGET_COLUMN, axis=1)
y = data[TARGET_COLUMN]

# Encode labels (important for better class separation)
label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

# One-hot encode features
X = pd.get_dummies(X)

# Train better model
model = RandomForestClassifier(
    n_estimators=200,
    max_depth=8,
    class_weight="balanced",
    random_state=42
)

model.fit(X, y_encoded)

training_columns = X.columns


def predict_stage(user_input):

    # If ranges exist → use LOW value (dataset uses single values)
    if "Age_low" in user_input:
        user_input["Age"] = user_input["Age_low"]

    if "Systolic_low" in user_input:
        user_input["Systolic"] = user_input["Systolic_low"]

    if "Diastolic_low" in user_input:
        user_input["Diastolic"] = user_input["Diastolic_low"]

    df = pd.DataFrame([user_input])
    df.columns = df.columns.str.strip()

    df = pd.get_dummies(df)
    df = df.reindex(columns=training_columns, fill_value=0)

    prediction = model.predict(df)[0]

    # Decode back to original label
    return label_encoder.inverse_transform([prediction])[0]