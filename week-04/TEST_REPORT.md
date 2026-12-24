
# Week 4 - Test Report

## Test Case 1: Dataset Loading

Input: Built-in Wine dataset.

Expected: Dataset contains valid feature and target arrays.

Actual: To be recorded after execution.

Result: 
1. DATASET INFORMATION
Dataset: Wine
Features: 13
Total samples: 178
Classes: ['class_0' 'class_1' 'class_2']

2. DATA SPLIT
Development samples: 142
Test samples: 36

## Test Case 2: Decision Tree Depth Comparison

Input: Tree depths 1, 3 and 5.

Expected: Training and validation Macro F1 scores are calculated.

Actual: To be recorded after execution.

Result: 
DEPTH COMPARISON
Depth: 1 | Training F1: 0.522 | Validation F1: 0.503
Depth: 3 | Training F1: 0.997 | Validation F1: 0.927
Depth: 5 | Training F1: 1.0 | Validation F1: 0.92

## Test Case 3: Grid Search

Input: Different maximum depths and minimum leaf sizes.

Expected: Best configuration is selected using five-fold cross-validation.

Actual: To be recorded after execution.

Result: 
GRID SEARCH
Best Parameters: {'max_depth': 3, 'min_samples_leaf': 2}
Best Validation Macro F1: 0.933

## Test Case 4: Confusion Matrix

Input: Predictions on held-out Wine test data.

Expected: Confusion matrix total equals the number of test samples.

Actual: To be recorded after execution.

Result: Confusion Matrix:
Class order: [np.str_('class_0'), np.str_('class_1'), np.str_('class_2')]
[[12  0  0]
 [ 0 14  0]
 [ 0  0 10]]

## Test Case 5: Single Input Prediction

Input: One test observation.

Expected: One valid class prediction.

Actual: To be recorded after execution.

Result: Single input prediction shape: (1,)
Single input prediction: [0]
Single input test: PASSED

## Test Case 6: Empty Input

Input: Empty feature array.

Expected: Model raises a ValueError.

Actual: To be recorded after execution.

Result: Empty input test: EXPECTED ERROR
Error: Found array with 0 sample(s) (shape=(0, 13)) while a minimum of 1 is required by DecisionTreeClassifier.

## Test Case 7: Regression Metrics

Input:
Actual: [12, 18, 24, 30]
Predicted: [10, 20, 22, 34]

Expected:
MAE = 2.5
RMSE = approximately 2.646
R2 = approximately 0.8444

Actual: To be recorded after execution.

Result: REGRESSION METRICS
Actual values: [12. 18. 24. 30.]
Predicted values: [10. 20. 22. 34.]
MAE: 2.5
RMSE: 2.6457513110645907
R2: 0.8444444444444444
