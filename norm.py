import numpy as np

a = np.array([[1, 2, 3],
             [7, 8, 9]])
b = np.array([[4, 5, 5],
             [2, 5, 8],
             [3, 7, 0]])

print(np.dot(a, b))

c = np.array([[0, 1, 2, 4],
              [3, 4, 5, 7],
              [6, 7, 8, 8]])

c_t = c.T

d = np.array([[0, 1, 2, 6],
              [3, 4, 5, 5],
              [6, 7, 9, 5],])

print(np.dot(c_t, d))
print(np.eye(5))
print(np.linalg.det(b))
print(np.linalg.inv(b))
# print(np.sum(a * b))

# c = np.array([1, 1, -1, -1])

# print(np.linalg.norm(c))
# print(np.linalg.norm(c, 1))

