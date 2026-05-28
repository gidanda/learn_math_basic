import numpy as np
import matplotlib.pyplot as plt

# def arrow(start, size, color):
#     plt.quiver(start[0], start[1], size[0], size[1],
#                angles="xy", scale_units="xy", scale=1, color=color)
    
# s = np.array([0, 0])
# a = np.array([2, 3])
# A = np.array([[2, -1],
#               [2, -2]])

# ev = np.linalg.eig(A)

# print(ev[0])
# print(ev[1])

# b = np.dot(A, a)

# arrow(s, a, color="black")
# arrow(s, b, color="blue")

# plt.xlim([-3, 3])
# plt.ylim([-3, 3])
# plt.xlabel("x", size=14)
# plt.ylabel("y", size=14)
# plt.grid()
# plt.gca().set_aspect("equal")
# plt.show()

def cos_sim(vec1, vec2):
    return np.dot(vec1, vec2) / (np.linalg.norm(vec1) * np.linalg.norm(vec2))

a = np.array([2, 2, 2, 2])
b = np.array([1, 1, 1, 1])
c = np.array([-1, -1, -1, -1])

print(cos_sim(a, b))
print(cos_sim(b, c))
print(cos_sim(c, a))