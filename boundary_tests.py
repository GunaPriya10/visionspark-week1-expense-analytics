
import numpy as np
from sklearn.linear_model import LinearRegression

print("WEEK 3 - BOUNDARY TESTING")

# Test 1: Normal prediction
X = np.array([[1], [2], [3], [4]], dtype=float)
y = np.array([7, 9, 11, 13], dtype=float)

model = LinearRegression()
model.fit(X, y)

prediction = model.predict(np.array([[5]], dtype=float))

print("\nTEST 1: Normal prediction")
print("Input: [[5]]")
print("Actual prediction:", prediction)
print("Expected prediction: approximately 15")
print("Result:", "Passed" if abs(prediction[0] - 15) < 1e-6 else "Failed")


# Test 2: Single observation
single = model.predict(np.array([[6]], dtype=float))

print("\nTEST 2: Single observation")
print("Prediction:", single)
print("Output shape:", single.shape)
print("Expected shape: (1,)")
print("Result:", "Passed" if single.shape == (1,) else "Failed")


# Test 3: Empty input
print("\nTEST 3: Empty input")

try:
    model.predict(np.empty((0, 1)))
    print("Unexpectedly accepted empty input")
    print("Result: Failed")
except ValueError as error:
    print("Empty input rejected correctly")
    print("Error type:", type(error).__name__)
    print("Result: Passed")
