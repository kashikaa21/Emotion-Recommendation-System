# trainmodel.py

import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 1️⃣ Load your dataset
data = pd.read_csv("dataset.csv")  # make sure the CSV is in the same folder

# 2️⃣ Clean text
data['text'] = data['text'].str.strip().str.lower()
data['emotion'] = data['emotion'].str.strip().str.lower()

# 3️⃣ Convert text to numbers
vectorizer = TfidfVectorizer()
X_vec = vectorizer.fit_transform(data['text'])
y = data['emotion']

# 4️⃣ Train Logistic Regression model
model = LogisticRegression(max_iter=200)
model.fit(X_vec, y)

# 5️⃣ Predict on the same data (for testing)
y_pred = model.predict(X_vec)
accuracy = accuracy_score(y, y_pred)
print(f"Accuracy on full data: {accuracy:.2f}")

# 6️⃣ Save model and vectorizer for Flask backend
joblib.dump(model, "emotion_model.joblib")
joblib.dump(vectorizer, "vectorizer.joblib")
print("Model and vectorizer saved successfully!")
