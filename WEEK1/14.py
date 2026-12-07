
import numpy as np

# Creating two NumPy arrays
a = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])

b = np.array([[9, 8, 7],
              [6, 5, 4],
              [3, 2, 1]])

print("Array A:")
print(a)

print("Array B:")
print(b)

# 1. Array Addition
print("\nArray Addition:")
print(a + b)

# 2. Array Multiplication (element-wise)
print("\nArray Multiplication:")
print(a * b)

# 3. Matrix Multiplication
print("\nMatrix Multiplication:")
print(np.dot(a, b))

# 4. Maximum value from Array A
print("\nMaximum value in Array A:")
print(np.max(a))

# 5. Minimum value from each column of Array A
print("\nMinimum value of each column:")
print(np.min(a, axis=0))

# 6. Sum of each row of Array A
print("\nSum of each row:")
print(np.sum(a, axis=1))

# 7. Average of each column of Array A
print("\nAverage of each column:")
print(np.mean(a, axis=0))
