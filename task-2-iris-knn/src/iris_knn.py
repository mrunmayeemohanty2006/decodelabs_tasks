
import os

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler


# ---------------------------------------------------------
# 1. Load the Iris dataset
# ---------------------------------------------------------

iris = load_iris()

X = iris.data
y = iris.target

# Create a DataFrame for easier exploration
df = pd.DataFrame(X, columns=iris.feature_names)
df["species"] = iris.target_names[y]

print("Dataset shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nSpecies distribution:")
print(df["species"].value_counts())


# ---------------------------------------------------------
# 2. Split the data into training and testing sets
# ---------------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)

print("\nTraining samples:", X_train.shape[0])
print("Testing samples:", X_test.shape[0])


# ---------------------------------------------------------
# 3. Feature scaling
# ---------------------------------------------------------

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)


# ---------------------------------------------------------
# 4. Find a reasonable K using error rate
# ---------------------------------------------------------

k_values = range(1, 21)
error_rates = []

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train_scaled, y_train)

    predictions = knn.predict(X_test_scaled)

    error_rate = 1 - accuracy_score(y_test, predictions)
    error_rates.append(error_rate)

best_k = list(k_values)[error_rates.index(min(error_rates))]

print("\nK-value experiment:")
for k, error in zip(k_values, error_rates):
    print(f"K={k:2d} | Error rate={error:.3f}")

print("\nSelected K:", best_k)


# ---------------------------------------------------------
# 5. Train the final KNN model
# ---------------------------------------------------------

model = KNeighborsClassifier(n_neighbors=best_k)

model.fit(X_train_scaled, y_train)


# ---------------------------------------------------------
# 6. Make predictions
# ---------------------------------------------------------

y_pred = model.predict(X_test_scaled)


# ---------------------------------------------------------
# 7. Evaluate the model
# ---------------------------------------------------------

accuracy = accuracy_score(y_test, y_pred)

print("\nFinal Model Evaluation")
print("----------------------")
print(f"Accuracy: {accuracy:.4f}")

print("\nClassification Report:")
print(
    classification_report(
        y_test,
        y_pred,
        target_names=iris.target_names,
    )
)


# ---------------------------------------------------------
# 8. Create results directory
# ---------------------------------------------------------

os.makedirs("results", exist_ok=True)


# ---------------------------------------------------------
# 9. Confusion matrix visualization
# ---------------------------------------------------------

cm = confusion_matrix(y_test, y_pred)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=iris.target_names,
)

disp.plot()
plt.title("KNN Confusion Matrix")
plt.tight_layout()
plt.savefig("results/confusion_matrix.png")
plt.close()


# ---------------------------------------------------------
# 10. K vs Error Rate visualization
# ---------------------------------------------------------

plt.figure(figsize=(8, 5))

plt.plot(k_values, error_rates, marker="o")

plt.xlabel("K")
plt.ylabel("Error Rate")
plt.title("KNN: K Value vs Error Rate")

plt.xticks(list(k_values))
plt.grid(True)

plt.tight_layout()
plt.savefig("results/knn_error_rate.png")
plt.close()

print("\nResults saved to the results/ folder.")

