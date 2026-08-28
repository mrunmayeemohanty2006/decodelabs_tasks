# DecodeLabs Project 2 — Iris Flower Classification using KNN

## Overview

This project implements a supervised machine learning classification model using the Iris dataset and the K-Nearest Neighbors (KNN) algorithm.

The model predicts the species of an Iris flower using four measurements:

* Sepal length
* Sepal width
* Petal length
* Petal width

The three possible classes are:

* Setosa
* Versicolor
* Virginica

---

## Objective

The objective is to build a classification model that can predict the species of an Iris flower from its physical measurements.

This project demonstrates the fundamental machine learning workflow:

```text
Dataset
   ↓
Train/Test Split
   ↓
Feature Scaling
   ↓
KNN Model
   ↓
Prediction
   ↓
Evaluation
```

---

## Dataset

The project uses the Iris dataset provided by `scikit-learn`.

The dataset contains:

* 150 samples
* 4 numerical features
* 3 target classes

### Features

| Feature      | Description                        |
| ------------ | ---------------------------------- |
| Sepal Length | Length of the sepal in centimeters |
| Sepal Width  | Width of the sepal in centimeters  |
| Petal Length | Length of the petal in centimeters |
| Petal Width  | Width of the petal in centimeters  |

### Target Classes

| Encoded Value | Species    |
| ------------: | ---------- |
|             0 | Setosa     |
|             1 | Versicolor |
|             2 | Virginica  |

---

## Machine Learning Approach

### 1. Feature and Target Separation

The four flower measurements are used as the input features `X`.

The species labels are used as the target `y`.

```text
X → Flower measurements
y → Flower species
```

---

### 2. Train/Test Split

The dataset is divided into:

* 80% training data
* 20% testing data

The training data is used to build the model.

The testing data contains unseen examples and is used to evaluate how well the model generalizes.

A fixed `random_state` is used to make the experiment reproducible.

---

### 3. Feature Scaling

KNN is a distance-based algorithm.

Since the features may have different distributions, `StandardScaler` is used to standardize the features before applying KNN.

The scaler is fitted only on the training data:

```python
X_train_scaled = scaler.fit_transform(X_train)
```

The same transformation is then applied to the test data:

```python
X_test_scaled = scaler.transform(X_test)
```

This prevents information from the test set from leaking into the training process.

---

## K-Nearest Neighbors

KNN classifies a new data point by looking at its nearest training examples.

The neighbors vote on the predicted class.

For example:

```text
K = 5

Nearest neighbors:

Setosa       → 3 votes
Versicolor   → 2 votes
Virginica    → 0 votes

Prediction → Setosa
```

The value of `K` controls how many neighboring examples are considered.

A very small K can make the model sensitive to individual examples, while a very large K can make the model less sensitive to local patterns.

---

## K-Value Experiment

Different values of K are tested from 1 through 20.

For each K value, the model's error rate is calculated:

```text
Error Rate = 1 - Accuracy
```

The resulting K-versus-error-rate graph is saved as:

```text
results/knn_error_rate.png
```

The K value producing the lowest test error in this experiment is selected for the final model.

---

## Model Evaluation

The final model is evaluated using:

### Accuracy

The proportion of test predictions that are correct.

### Precision

Measures how many predictions made for a class were actually correct.

### Recall

Measures how many actual examples of a class were correctly identified.

### F1 Score

Combines precision and recall into a single metric.

### Confusion Matrix

Shows how the actual classes compare with the model's predicted classes.

The confusion matrix is saved as:

```text
results/confusion_matrix.png
```

---

## Results

The final accuracy, precision, recall, and F1 score are calculated directly when the program runs.

The program prints the complete classification report in the terminal.

The project intentionally does not hardcode model results so that the reported results always correspond to the actual experiment.

---

## Project Structure

```text
decode-labs-project-2/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── src/
│   └── iris_knn.py
│
└── results/
    ├── confusion_matrix.png
    └── knn_error_rate.png
```

---

## Technologies Used

* Python
* NumPy
* Pandas
* Scikit-learn
* Matplotlib

---

## How to Run

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
cd decode-labs-project-2
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the project

```bash
python src/iris_knn.py
```

The terminal will display:

* Dataset information
* K-value experiments
* Selected K
* Accuracy
* Precision
* Recall
* F1 score
* Classification report

The visualizations will be generated in the `results/` directory.

---

## Learning Outcomes

Through this project, I practiced the fundamental supervised machine learning workflow:

* Understanding datasets
* Separating features and targets
* Train/test splitting
* Preventing data leakage
* Feature scaling
* KNN classification
* Hyperparameter experimentation
* Model prediction
* Model evaluation
* Confusion matrix analysis
* Machine learning visualization
* Reproducible experimentation

---

## Conclusion

This project demonstrates how a supervised machine learning model can classify Iris flowers based on their physical measurements.

The project follows the complete workflow:

```text
Iris Dataset
      ↓
Feature / Target Separation
      ↓
Train / Test Split
      ↓
Feature Scaling
      ↓
KNN Experimentation
      ↓
Final KNN Model
      ↓
Predictions
      ↓
Evaluation
      ↓
Visualization
```

The project was built to focus not only on obtaining predictions, but also on understanding the reasoning behind each step of the machine learning process.
