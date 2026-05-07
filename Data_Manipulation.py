import numpy as np

# Sample sales data
sales = np.array([100, 250, 75, 300, 150, 400, 50, 200])

# Reshape to 2D
sales_2d = sales.reshape(2, 4)
print("Reshaped:\n", sales_2d)

# Filter data (sales > 200)
high_sales = sales[sales > 200]
print("High sales:", high_sales)

# Replace values
sales[sales < 100] = 0
print("After replacement:", sales)