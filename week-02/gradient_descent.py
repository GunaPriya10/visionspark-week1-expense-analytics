
import numpy as np
import matplotlib.pyplot as plt

# Training data
x = np.array([1., 2., 3.])
y = np.array([2., 4., 6.])

# Learning rates
learning_rates = [0.01, 0.05, 0.1, 0.3]

iterations = 20

# Store loss values for plotting
loss_histories = {}

print("GRADIENT DESCENT EXPERIMENT")
print("---------------------------")

for rate in learning_rates:

    # Reset weight for every learning rate
    w = 0.0
    losses = []

    for step in range(iterations + 1):

        residual = w * x - y
        loss = np.mean(residual ** 2)
        gradient = 2 * np.mean(x * residual)

        losses.append(loss)

        if step < iterations:
            w = w - rate * gradient

    loss_histories[rate] = losses
    print("Loss history:", [round(value, 6) for value in losses])

    print("\nLearning rate:", rate)
    print("Initial loss:", round(losses[0], 4))
    print("Final loss:", round(losses[-1], 4))
    print("Final weight:", round(w, 4))

# Plot loss against iterations
for rate, losses in loss_histories.items():
    plt.plot(range(iterations + 1), losses, label=f"Rate = {rate}")

plt.yscale("log")
plt.xlabel("Iterations")
plt.ylabel("Loss (log scale)")
plt.title("Gradient Descent: Learning Rate Comparison")
plt.legend()
plt.grid(True)

plt.savefig("gradient_descent_loss.png")
plt.show()

print("\nGraph saved as gradient_descent_loss.png")
