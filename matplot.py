import matplotlib.pyplot as plt

x = [1,2,3,4,5]
y = [1,2,3,4,5]

# plt.plot(x, y)
# plt.show()

# # # # add the formatting one by one
# plt.plot(x, y, "b--")# g^,r--,b--,b-,ro
# plt.show()

# # # show how to limit the numbers on each axis
# plt.plot(x, y)
# plt.axis([0, 10, 0, 200])
# plt.show()

# plt.plot(x, y, "r--", label = "Y = X", linewidth = 4)
# plt.axis([0, 10, 0, 50])
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.title("Sample Graph")
# plt.legend()
# plt.show()

# plt.plot([1,2,3,4,5], [1,4,9,16,25], "r--", label = "Y = X**2", linewidth = 5)
# plt.plot([1,2,3,4,5], [1,8,27,64,125], "g--", label = "Y = X**3", linewidth = 3)
# plt.axis([0, 10, 0, 200])
# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")
# plt.title("Sample Graph")
# plt.legend()
# plt.show()

import numpy as np

x = np.arange(0, 10, 0.2)
print(x)

y1 = x**2
y2 = x**3

plt.plot(x, x**2, "g--", x, x**3,"b--")
plt.show()