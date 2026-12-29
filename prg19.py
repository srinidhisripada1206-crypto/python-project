import numpy as np

# Create arrays from different sources
a = np.array([1, 2, 3, 4, 5])
b = np.arange(1, 7)
c = np.zeros((2, 2))

print("a =", a)
print("b =", b)
print("c =\n", c)

# Different shape and reshape
x = b.reshape(2, 3)
print("Reshaped:\n", x)
print("Shape:", x.shape)

# Indexing and slicing
print("Index:", x[0, 1])
print("Slice:", x[:, 1:3])

# Add array indexes
print("Indexes:", np.arange(len(a)))

# Arithmetic operations
print("Addition:", x + 2)
print("Multiplication:", x * 2)

# Logic operation
print("Greater than 3:", x[x > 3])

# Aggregation functions
print("Sum:", np.sum(x))
print("Mean:", np.mean(x))
print("Max:", np.max(x))
print("Min:", np.min(x))