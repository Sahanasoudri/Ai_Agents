from sklearn.linear_model import LogisticRegression
import numpy as np

# Example: fraud detection
X = np.array([[100, 1], [5000, 0], [200, 1], [10000, 0]])  # [amount, is_foreign]
y = np.array([0, 1, 0, 1])  # 1 = fraud

model = LogisticRegression()
model.fit(X, y)

new_txn = np.array([[3000, 1]])
prediction = model.predict(new_txn)

print("Fraud detected" if prediction[0] == 1 else "Transaction safe")
