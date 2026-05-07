import numpy as np

# Create sample data
numbers = np.array([10, 20, 30, 40, 50])

# Element-wise operations
print("Original:", numbers)
print("Add 5:", numbers + 5)
print("Multiply by 2:", numbers * 2)
print("Square:", numbers ** 2)

# Statistical functions
print("Mean:", np.mean(numbers))
print("Median:", np.median(numbers))
print("Sum:", np.sum(numbers))
print("Min:", np.min(numbers))
print("Max:", np.max(numbers))