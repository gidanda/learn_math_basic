import numpy as np
import matplotlib.pyplot as plt

n = 1000
x = np.random.randn(n)
y = np.random.randn(n)

plt.scatter(x, y)
plt.grid()
plt.show()