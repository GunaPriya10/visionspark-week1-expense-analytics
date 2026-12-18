
import numpy as np

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.pipeline import make_pipeline

from sklearn.dummy import DummyRegressor, DummyClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC

from sklearn.datasets import load_wine

from sklearn.metrics import (
    mean_absolute_error,
    accuracy_score,
    f1_score
)


print("=" * 55)
print("WEEK 3 - SUPERVISED PREDICTION COMPARISON")
print("=" * 55)


# --------------------------------------------------
# EXPERIMENT 1: REGRESSION
# --------------------------------------------------

print("\nEXPERIMENT 1: DELIVERY TIME REGRESSION")

# Generate synthetic delivery data
rng = np.random.RandomState(42)

distance = rng.uniform(1, 20, 120)
weight = rng.uniform(0.5, 10, 120)
traffic = rng.uniform(1, 5, 120)

X_reg = np.column_stack((distance, weight, traffic))

y_reg = (
    10
    + 2.5 * distance
    + 1.2 * weight
    + 4 * traffic
    + rng.normal(0, 3, 120)
)

X_reg_dev, X_reg_test, y_reg_dev, y_reg_test = (
    train_test_split(
        X_reg,
        y_reg,
        test_size=0.25,
        random_state=42
    )
)

regressors = {
    "Dummy": DummyRegressor(strategy="mean"),
    "Linear": LinearRegression(),
    "Polynomial": make_pipeline(
        PolynomialFeatures(2, include_bias=False),
        LinearRegression()
    )
}

regression_results = {}

print("Development rows:", len(X_reg_dev))
print("Test rows:", len(X_reg_test))

for name, model in regressors.items():

    scores = -cross_val_score(
        model,
        X_reg_dev,
        y_reg_dev,
        cv=5,
        scoring="neg_mean_absolute_error"
    )

    regression_results[name] = scores.mean()

    print(
        name,
        "Validation MAE:",
        round(scores.mean(), 3)
    )

best_reg_name = min(
    regression_results,
    key=regression_results.get
)

best_reg_model = regressors[best_reg_name]

best_reg_model.fit(X_reg_dev, y_reg_dev)

reg_predictions = best_reg_model.predict(X_reg_test)

print("\nSelected regression model:", best_reg_name)
print(
    "Held-out MAE:",
    round(mean_absolute_error(y_reg_test, reg_predictions), 3)
)

print("Prediction shape:", reg_predictions.shape)


# --------------------------------------------------
# EXPERIMENT 2: CLASSIFICATION
# --------------------------------------------------

print("\nEXPERIMENT 2: WINE CLASSIFICATION")

wine = load_wine()

X_cls = wine.data
y_cls = wine.target

X_cls_dev, X_cls_test, y_cls_dev, y_cls_test = (
    train_test_split(
        X_cls,
        y_cls,
        test_size=0.25,
        random_state=42,
        stratify=y_cls
    )
)

classifiers = {
    "Dummy": DummyClassifier(strategy="most_frequent"),

    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=2000)
    ),

    "KNN": make_pipeline(
        StandardScaler(),
        KNeighborsClassifier(n_neighbors=5)
    ),

    "SVM": make_pipeline(
        StandardScaler(),
        SVC(kernel="rbf")
    )
}

classification_results = {}

print("Development rows:", len(X_cls_dev))
print("Test rows:", len(X_cls_test))

for name, model in classifiers.items():

    scores = cross_val_score(
        model,
        X_cls_dev,
        y_cls_dev,
        cv=5,
        scoring="f1_macro"
    )

    classification_results[name] = scores.mean()

    print(
        name,
        "Validation Macro F1:",
        round(scores.mean(), 3)
    )

best_cls_name = max(
    classification_results,
    key=classification_results.get
)

best_cls_model = classifiers[best_cls_name]

best_cls_model.fit(X_cls_dev, y_cls_dev)

cls_predictions = best_cls_model.predict(X_cls_test)

print("\nSelected classification model:", best_cls_name)

print(
    "Held-out Accuracy:",
    round(accuracy_score(y_cls_test, cls_predictions), 3)
)

print(
    "Held-out Macro F1:",
    round(f1_score(y_cls_test, cls_predictions, average="macro"), 3)
)

print("Prediction shape:", cls_predictions.shape)

print(
    "Allowed wine classes:",
    np.unique(cls_predictions)
)

print("\nEXPERIMENT COMPLETED SUCCESSFULLY")
