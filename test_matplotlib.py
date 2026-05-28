import numpy as np
import matplotlib.pyplot as plt

# x = np.linspace(-5, 5)
# y1 = 2 * x
# y2 = 3 * x

# plt.xlabel("x value", size=14)
# plt.ylabel("y value", size=14)
# plt.title("My Graph")

# plt.grid()

# plt.plot(x, y1, label="y1")
# plt.plot(x, y2, label="y2", linestyle="dashed")
# plt.legend()
# plt.show()
    
data = np.array([0, 0, 1, 1, 1, 1, 2, 3, 3, 3, 4, 5, 6, 6, 7, 7, 7, 8,  8, 9])

plt.hist(data, bins=10)
plt.show()