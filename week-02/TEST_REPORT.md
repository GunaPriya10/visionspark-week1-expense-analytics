# Week 2 - Testing Report

## Test 1: Normal Study-Time Data

Input:
Eight fictional study-hour values and corresponding quiz marks.

Actual Results:
- Mean: 2.8125
- Median: 2.75
- Population variance: 1.55859375
- Sample variance: 1.78125
- Population standard deviation: 1.2484
- Sample standard deviation: 1.3346
- Dot product: 56
- Covariance: 18.640625
- Correlation: 0.994997

Result: Passed.

## Test 2: Outlier Analysis

Input:
Replaced the last study-hour value (5) with 25.

Actual Results:
- Original mean: 2.8125
- Outlier mean: 5.3125
- Original median: 2.75
- Outlier median: 2.75
- Original variance: 1.55859375
- Outlier variance: 56.24609375

Observation:
The outlier significantly increased the mean and variance,
while the median remained unchanged.

Result: Passed.

## Test 3: Constant Vector

Input:
[5, 5, 5, 5, 5, 5, 5, 5]

Expected Behaviour:
Mean should be 5, variance and standard deviation should
be zero, and correlation should be undefined.

Observed Behaviour:
Mean = 5
Variance = 0
Standard deviation = 0
Correlation = NaN

Explanation:
Correlation is undefined because the constant vector
has zero standard deviation.

Result: Passed.

## Test 4: Gradient Descent Comparison

Learning rates tested:
0.01, 0.05, 0.1 and 0.3.

Initial weight: 0.0
Initial loss: 18.6667

Observations:
- 0.01: Slow convergence.
- 0.05: Faster convergence.
- 0.1: Rapid convergence.
- 0.3: Loss increased significantly due to an excessively
  high learning rate.

The loss-versus-iteration graph is saved as
gradient_descent_loss.png.

Result: Experiment executed successfully.

## Test 5: Manual Gradient Verification

Input:
x = [1, 2, 3]
y = [2, 4, 6]
Initial weight = 0
Learning rate = 0.05

Residual:
[0*1-2, 0*2-4, 0*3-6]
= [-2, -4, -6]

Gradient:
2 * mean([1*(-2), 2*(-4), 3*(-6)])
= 2 * mean([-2, -8, -18])
= -18.6667

Weight update:
New weight = 0 - (0.05 * -18.6667)
New weight = 0.9333

The first gradient-descent update was verified manually.

## Limitations

1. The dataset contains only eight fictional observations.
2. Correlation does not establish causation.
3. The outlier of 25 hours is intentionally unrealistic.
4. A constant vector produces undefined correlation.
5. A very high learning rate can cause gradient descent
   to diverge.
6. The results cannot represent actual student performance.