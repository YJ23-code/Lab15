"""
Program Name: Plotting Cubic Numbers
Author: Yasir Jama
Purpose: Generate and plot cubic numbers using matplotlib.
Starter Code: None
Date: 12/19/2026
"""

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [1, 8, 27, 64, 125]

plt.plot(x, y, color="blue", linewidth=2)
plt.title("First 5 Cubes")
plt.xlabel("Value")
plt.ylabel("Cube of Value")
plt.grid(True)

plt.savefig("cubes_5.png")
plt.close()

x = list(range(1, 5001))
y = [number ** 3 for number in x]

plt.plot(x, y, color="green", linewidth=2)
plt.title("First 5000 Cubes")
plt.xlabel("Value")
plt.ylabel("Cube of Value")
plt.grid(True)

plt.savefig("cubes_5000.png")
plt.close()