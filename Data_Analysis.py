import numpy as np

# Student grades data
math_grades = np.array([85, 92, 78, 95, 88, 76, 90, 82])
science_grades = np.array([88, 85, 92, 78, 90, 95, 87, 84])

print("=== Student Grades Analysis ===\n")

# Basic statistics
print("Math Grades:", math_grades)
print(f"Math - Mean: {np.mean(math_grades):.1f}")
print(f"Math - Median: {np.median(math_grades):.1f}")
print(f"Math - Std Dev: {np.std(math_grades):.1f}\n")

print("Science Grades:", science_grades)
print(f"Science - Mean: {np.mean(science_grades):.1f}")
print(f"Science - Median: {np.median(science_grades):.1f}")
print(f"Science - Std Dev: {np.std(science_grades):.1f}\n")

# Combined analysis
all_grades = np.concatenate([math_grades, science_grades])
print(f"All grades - Min: {np.min(all_grades)}, Max: {np.max(all_grades)}")

# Students passing (grade >= 80)
passing_math = np.sum(math_grades >= 80)
print(f"Math passing students: {passing_math}/8")