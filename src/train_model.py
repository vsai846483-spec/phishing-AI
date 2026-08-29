import pandas as pd

from feature_extraction import extract_features


# 1. Load dataset
df = pd.read_csv("dataset/urls.csv")

print("Dataset loaded!")
print(df.head())

# 2. Extract features
feature_rows = []

for url in df["url"]:
    features = extract_features(url)
    feature_rows.append(features)

# 3. Convert features into DataFrame
X = pd.DataFrame(feature_rows)

# 4. Get labels
y = df["label"]

print("\nFeatures:")
print(X.head())

print("\nLabels:")
print(y.head())

from sklearn.model_selection import train_test_split


X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining samples:", len(X_train))
print("Testing samples:", len(X_test))


from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

from sklearn.ensemble import RandomForestClassifier


model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

print("\nModel training completed!")

from sklearn.metrics import accuracy_score

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nAccuracy:", accuracy)

from sklearn.metrics import classification_report
print("\nClassification Report:")
print(classification_report(y_test, predictions))


import joblib

# Train your model (make sure fit is called)
model.fit(X_train, y_train)

# Save the model
joblib.dump(model, "model/phishing_model.pkl")
print("Model trained and saved successfully!")