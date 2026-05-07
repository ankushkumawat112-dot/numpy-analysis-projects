import numpy as np

# Create arrays
arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.arange(10)  # 0 to 9
arr3 = np.zeros(5)    # 5 zeros
arr4 = np.ones(5)     # 5 ones
arr5 = np.linspace(0, 10, 5)  # 5 evenly spaced numbers

print("Array 1:", arr1)
print("Array 2:", arr2)
print("Zeros:", arr3)
print("Ones:", arr4)
print("Linspace:", arr5)
print("Shape:", arr1.shape)
print("Data type:", arr1.dtype)