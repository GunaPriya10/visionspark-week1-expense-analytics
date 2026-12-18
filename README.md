
# Week 3 - Supervised Prediction Comparison

## 1. Project Overview

This project compares supervised machine learning algorithms
for regression and classification.

The regression experiment predicts delivery time using a
synthetic dataset.

The classification experiment predicts wine categories
using the built-in Wine dataset from scikit-learn.

These are educational experiments and do not establish
real-world deployment performance.

## 2. Objectives

- Reproduce the supplied Week 3 walkthrough.
- Compare Dummy, Linear and Polynomial Regression.
- Compare Logistic Regression, KNN and SVM.
- Perform five-fold cross-validation.
- Evaluate selected models on held-out test data.
- Test normal and boundary input conditions.

## 3. Dataset Information

### Regression

A synthetic dataset containing 120 observations.

Features:
- Distance in kilometers
- Package weight in kilograms
- Traffic level

Target:
- Estimated delivery time in minutes

Data provenance: Generated locally using NumPy with a
fixed random seed. No external dataset is used.

### Classification

Dataset: Built-in Wine dataset.

Source: scikit-learn load_wine().

Features: 13 numerical chemical measurements.

Target: Three wine categories.

Data provenance: Loaded directly from scikit-learn.
No external file download is required.

## 4. Algorithms Used

### Regression
- Dummy Regressor
- Linear Regression
- Polynomial Regression

Evaluation metric: Mean Absolute Error (MAE).

Lower MAE indicates smaller average prediction error.

### Classification
- Dummy Classifier
- Logistic Regression
- K-Nearest Neighbors
- Support Vector Machine

Evaluation metrics:
- Accuracy
- Macro F1 score

## 5. Validation Method

The data is divided into development and held-out test sets.

Five-fold cross-validation is used on development data
for model comparison.

The selected model is fitted on all development rows
and evaluated once on held-out test rows.

The test data is not used for model selection.

## 6. Dependencies

- Python 3
- NumPy
- scikit-learn

Install using:

python -m pip install -r requirements.txt

## 7. Environment Setup

Create virtual environment:

python -m venv .venv

Activate on Windows:

.venv\Scripts\Activate.ps1

Install dependencies:

python -m pip install -r requirements.txt

## 8. Execution Order

Run the following commands:

python lesson.py

python supervised_comparison.py

python prediction_contract.py

python week3_comparison.py

python boundary_tests.py

## 9. Output Files

All generated text outputs are saved in the outputs folder.

The screenshots folder contains execution evidence.

## 10. Key Observations

1. Regression predicts numerical values, whereas
   classification predicts discrete categories.

2. Polynomial regression provides a more flexible model
   than ordinary linear regression, but additional
   complexity does not guarantee better validation results.

3. Feature scaling is included in the classification
   pipelines for Logistic Regression, KNN and SVM.

4. The held-out test set provides a separate evaluation
   after model selection.

## 11. Limitations

The delivery dataset is synthetic and does not represent
actual store deliveries.

The Wine dataset is a small benchmark dataset and does
not represent all possible wine samples.

Results depend on the dataset, split and model settings.

## 12. Reproducibility

Fixed random seeds are used to make the experiments
repeatable.

All datasets and generation instructions are included
in the source code.
