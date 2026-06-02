import numpy as np
import matplotlib.pyplot as plt

x = []
y = []
total = 0
num_front = 0
n = 5000

for i in range(n):
    if np.random.randint(2) == 1:
        num_front += 1

    total += 1
    x.append(i)
    y.append(num_front/total)

plt.plot(x, y)
plt.plot(x, [1/2]*n, linestyle="dashed")

plt.xlabel("x", size=14)
plt.ylabel("y", size=14)
plt.grid()

plt.show()