
import numpy as np

from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split, cross_validate, GridSearchCV
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report,
    f1_score,
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

print("=" * 65)
print("WEEK 4 - EVALUATION AND DECISION TREE")
print("=" * 65)

# 1. Load Wine Dataset
wine = load_wine()
X = wine.data
y = wine.target

print("\n1. DATASET INFORMATION")
print("Dataset: Wine")
print("Features:", X.shape[1])
print("Total samples:", X.shape[0])
print("Classes:", wine.target_names)

# 2. Stratified Train-Test Split
X_dev, X_test, y_dev, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\n2. DATA SPLIT")
print("Development samples:", len(X_dev))
print("Test samples:", len(X_test))

# 3. Compare Tree Depths
print("\n3. DEPTH COMPARISON")

for depth in [1, 3, 5]:

    model = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    scores = cross_validate(
        model,
        X_dev,
        y_dev,
        cv=5,
        scoring="f1_macro",
        return_train_score=True
    )

    print(
        "Depth:", depth,
        "| Training F1:", round(scores["train_score"].mean(), 3),
        "| Validation F1:", round(scores["test_score"].mean(), 3)
    )

# 4. Compare Shallow and Unrestricted Trees
print("\n4. SHALLOW VS UNRESTRICTED TREE")

for depth in [1, None]:

    model = DecisionTreeClassifier(
        max_depth=depth,
        random_state=42
    )

    model.fit(X_dev, y_dev)

    train_pred = model.predict(X_dev)

    print(
        "Depth:", depth,
        "| Training Accuracy:",
        round(accuracy_score(y_dev, train_pred), 3)
    )

# 5. Hyperparameter Grid Search
print("\n5. GRID SEARCH")

param_grid = {
    "max_depth": [1, 2, 3, 5, None],
    "min_samples_leaf": [1, 2, 4]
}

grid = GridSearchCV(
    DecisionTreeClassifier(random_state=42),
    param_grid,
    cv=5,
    scoring="f1_macro",
    return_train_score=True
)

grid.fit(X_dev, y_dev)

print("Best Parameters:", grid.best_params_)
print("Best Validation Macro F1:", round(grid.best_score_, 3))

# 6. Final Held-Out Test Evaluation
print("\n6. FINAL TEST EVALUATION")

best_model = grid.best_estimator_

test_pred = best_model.predict(X_test)

print("Test Accuracy:", round(
    accuracy_score(y_test, test_pred), 3
))

print("Test Macro F1:", round(
    f1_score(y_test, test_pred, average="macro"), 3
))

print("\nConfusion Matrix:")
cm = confusion_matrix(
    y_test,
    test_pred,
    labels=[0, 1, 2]
)

print("Class order:", list(wine.target_names))
print(cm)

print("\nPer-Class Classification Report:")
print(classification_report(
    y_test,
    test_pred,
    target_names=wine.target_names,
    zero_division=0
))

print("Confusion Matrix Total:", cm.sum())
print("Expected Test Samples:", len(y_test))

# 7. Identify a Misclassified Example
print("\n7. CLASSIFICATION ERROR ANALYSIS")

wrong = np.where(test_pred != y_test)[0]

if len(wrong) > 0:

    i = wrong[0]

    print("Misclassified test sample index:", i)
    print("Actual class:", wine.target_names[y_test[i]])
    print("Predicted class:", wine.target_names[test_pred[i]])

else:
    print("No misclassified samples in this test run.")

# 8. Regression Metrics
print("\n8. REGRESSION METRICS")

true = np.array([12., 18., 24., 30.])
predicted = np.array([10., 20., 22., 34.])

print("Actual values:", true)
print("Predicted values:", predicted)

print("MAE:", mean_absolute_error(true, predicted))

print("RMSE:", np.sqrt(
    mean_squared_error(true, predicted)
))

print("R2:", r2_score(true, predicted))

# 9. Boundary and Prediction Tests
print("\n9. BOUNDARY TESTING")

single_prediction = best_model.predict(X_test[:1])

print("Single input prediction shape:", single_prediction.shape)
print("Single input prediction:", single_prediction)

assert single_prediction.shape == (1,)
assert single_prediction[0] in [0, 1, 2]

print("Single input test: PASSED")

try:
    best_model.predict(np.empty((0, X.shape[1])))
except ValueError as error:
    print("Empty input test: EXPECTED ERROR")
    print("Error:", str(error).splitlines()[0])

# 10. Final Summary
print("\n10. FINAL SUMMARY")
print("Selected Model:", type(best_model).__name__)
print("Selected Parameters:", grid.best_params_)
print("Final Macro F1:", round(
    f1_score(y_test, test_pred, average="macro"), 3
))

print("\nWEEK 4 EXPERIMENT COMPLETED")
print("=" * 65)
