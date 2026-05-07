import numpy as np

# Create 2D array
data = np.array([[1, 2, 3],
                 [4, 5, 6],
                 [7, 8, 9]])

print("2D Array:\n", data)
print("Shape:", data.shape)
print("Row 1:", data[0])
print("Column 2:", data[:, 1])
print("Element [1,2]:", data[1, 2])