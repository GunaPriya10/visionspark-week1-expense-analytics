
# Week 3 - Testing Report

## Test 1: Normal Regression Prediction

**Input:** Training data follows y = 2x + 5.

**Expected Behaviour:** Input x = 5 should produce approximately 15.

**Actual Behaviour:** Refer to boundary_test_output.txt.

**Result:** Recorded after execution.

## Test 2: Single Observation

**Input:** One new observation [[6]].

**Expected Behaviour:** The model should return one prediction with shape (1,).

**Actual Behaviour:** Refer to boundary_test_output.txt.

**Result:** Recorded after execution.

## Test 3: Empty Input

**Input:** An array with zero observations and one feature.

**Expected Behaviour:** The model should reject empty input with a ValueError.

**Actual Behaviour:** Refer to boundary_test_output.txt.

**Result:** Recorded after execution.

## Test 4: Regression Comparison

**Input:** Synthetic delivery dataset with 120 observations.

**Expected Behaviour:** All three regressors should be evaluated using the same development split and five-fold cross-validation.

**Actual Behaviour:** Refer to week3_comparison_output.txt.

**Result:** Recorded after execution.

## Test 5: Wine Classification

**Input:** Built-in Wine dataset.

**Expected Behaviour:** All classifiers should be evaluated using the same development split. Predictions must belong to the valid wine classes.

**Actual Behaviour:** Refer to week3_comparison_output.txt.

**Result:** Recorded after execution.
