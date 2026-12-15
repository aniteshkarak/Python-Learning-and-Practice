
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# Create a simple dataset
data = {
    'Hours': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    'Marks': [20, 25, 35, 40, 50, 55, 65, 70, 80, 90]
}

df = pd.DataFrame(data)

# Display dataset
print("Original Dataset:")
print(df)

# Separate input and output
X = df['Hours'].values
y = df['Marks'].values

# Calculate linear regression
m, c = np.polyfit(X, y, 1)

# Predict values
y_pred = m * X + c

# Calculate Mean Squared Error
mse = np.mean((y - y_pred) ** 2)

# Display results
print("\nLinear Regression Results:")
print("Slope:", round(m, 2))
print("Intercept:", round(c, 2))
print("Mean Squared Error:", round(mse, 2))

# Predict marks for 11 study hours
hours = 11
prediction = m * hours + c
print("\nPredicted Marks for 11 Hours:", round(prediction, 2))

# Plot graph
plt.scatter(X, y, color='blue', label='Actual Data')
plt.plot(X, y_pred, color='red', label='Regression Line')

plt.title("Linear Regression")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.legend()
plt.grid()
plt.tight_layout()

# Save and show graph
plt.savefig(Path(__file__).parent / "linear_regression.png")
plt.show()
