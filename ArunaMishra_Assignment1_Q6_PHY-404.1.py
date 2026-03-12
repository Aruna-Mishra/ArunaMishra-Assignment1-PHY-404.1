#Name: ARUNA MISHRA
#Batch: 2025 PhD
#Assignment-I, Q6

import numpy as np
import matplotlib.pyplot as plt

sigma = 5.67 * 10**(-8)
alpha0 = 1
sigma0 = 1
gradT = 1
R0 = 1
r = 0.1

T = np.arange(300, 1001, 100)

F_a = -(16*sigma*T**3)/(3*(alpha0+sigma0)*r**2) * gradT

F_b = -(16*sigma*T**3)/(3*(alpha0+sigma0)*r) * gradT

F_c = -(16*sigma*T**3)/(3*(alpha0+sigma0)*np.exp(-r/R0)) * gradT


plt.plot(T, F_a, label = "Q6, (a)")
plt.plot(T, F_b, label = "Q6, (b)")
plt.plot(T, F_c, label = "Q6, (c)")
plt.xlabel("Temperature (K)")
plt.ylabel("F(T)")
plt.title("Rosseland approximation for the energy flux as a function of Temperature (Q6)")
plt.legend()
plt.grid()
plt.show()