
import numpy as np

# Eight days of study hours
study_hours = np.array(
    [1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0]
)

# Corresponding quiz marks
quiz_marks = np.array(
    [42, 48, 55, 62, 68, 74, 81, 88]
)

# Basic statistics
print("STUDY-TIME STATISTICS")
print("---------------------")

print("Mean:", np.mean(study_hours))
print("Median:", np.median(study_hours))

print("Population variance:", np.var(study_hours))
print("Sample variance:", np.var(study_hours, ddof=1))

print("Population standard deviation:", np.std(study_hours))
print("Sample standard deviation:", np.std(study_hours, ddof=1))

# Dot product
vector_a = np.array([2, 3, 4])
vector_b = np.array([5, 6, 7])

print("\nDot product:", np.dot(vector_a, vector_b))

# Covariance and correlation
covariance = np.cov(study_hours, quiz_marks, ddof=0)[0, 1]
correlation = np.corrcoef(study_hours, quiz_marks)[0, 1]

print("Covariance:", covariance)
print("Correlation:", correlation)
# Outlier experiment

with_outlier = study_hours.copy()
with_outlier[-1] = 25

print("\nOUTLIER ANALYSIS")
print("----------------")

print("Original mean:", np.mean(study_hours))
print("Outlier mean:", np.mean(with_outlier))

print("Original median:", np.median(study_hours))
print("Outlier median:", np.median(with_outlier))

print("Original variance:", np.var(study_hours))
print("Outlier variance:", np.var(with_outlier))
# Constant vector boundary test

constant_hours = np.array([5, 5, 5, 5, 5, 5, 5, 5])

print("\nCONSTANT VECTOR TEST")
print("--------------------")

print("Mean:", np.mean(constant_hours))
print("Variance:", np.var(constant_hours))
print("Standard deviation:", np.std(constant_hours))

constant_correlation = np.corrcoef(
    constant_hours, quiz_marks
)[0, 1]

print("Correlation:", constant_correlation)