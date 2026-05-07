import numpy as np

# Monthly sales data for 3 products
product_a = np.array([200, 250, 300, 280, 320, 350])
product_b = np.array([150, 180, 220, 200, 240, 260])
product_c = np.array([100, 120, 140, 130, 160, 180])

print("=== Monthly Sales Analysis ===\n")
print("Product A:", product_a)
print("Product B:", product_b)
print("Product C:", product_c, "\n")

# Total sales per month
total_sales = product_a + product_b + product_c
print("Total Sales per Month:", total_sales)
print(f"Total Revenue: ${np.sum(total_sales)}")
print(f"Average Monthly Sales: ${np.mean(total_sales):.1f}")
print(f"Best Month: Month {np.argmax(total_sales) + 1}")