import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import confusion_matrix


cm = confusion_matrix(y_test, predictions)

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues"
)

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Phishing Detection Confusion Matrix")

plt.show()

model.fit(X_train, y_train)

import joblib
joblib.dump(model, "../model/phishing_model.pkl")

print("\nModel saved successfully!")
