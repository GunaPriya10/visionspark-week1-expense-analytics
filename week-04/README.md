
# Week 4 - Evaluation and Decision Tree

## Project Overview

This project evaluates Decision Tree classification using the built-in Wine dataset. Different tree depths and leaf-size configurations are compared to understand model complexity and generalization.

## Objectives

- Compare decision trees with depths 1, 3 and 5.
- Compare shallow and unrestricted trees.
- Perform cross-validation and hyperparameter tuning.
- Evaluate the selected model using a confusion matrix and Macro F1.
- Analyze classification errors.
- Calculate regression evaluation metrics.
- Perform boundary testing.

## Dataset

The Wine dataset is obtained from Scikit-learn's built-in datasets. No external dataset download is required.

## Technologies Used

- Python
- NumPy
- Scikit-learn

## Project Files

- lesson.py: Reproduces the Iris decision tree walkthrough.
- metrics_workshop.py: Demonstrates classification and regression metrics.
- tree_depth.py: Compares decision tree depths.
- week4_decision_tree.py: Main independent experiment.
- PLAN.md: Implementation plan.
- TEST_REPORT.md: Testing documentation.

## Environment Setup

Create a virtual environment:

    python -m venv .venv

Activate it on Windows:

    .venv\Scripts\activate

Install dependencies:

    python -m pip install -r requirements.txt

## Execution Order

Run these commands in the VS Code terminal:

    python lesson.py

    python metrics_workshop.py

    python tree_depth.py

    python week4_decision_tree.py

## Output Evidence

The actual execution results are saved in the output text files generated using the commands in the submission instructions.

## Model Evaluation

The project uses training scores, cross-validation Macro F1, confusion matrix, per-class precision and recall, and regression metrics.

## Observations and Limitations

Decision tree depth affects model complexity. A shallow tree may underfit, while an unrestricted tree may overfit.

The Wine dataset is a small built-in teaching dataset. Its results should not be treated as evidence of performance in a real-world deployment.

The final test set is reserved for evaluation and is not used for hyperparameter tuning.
