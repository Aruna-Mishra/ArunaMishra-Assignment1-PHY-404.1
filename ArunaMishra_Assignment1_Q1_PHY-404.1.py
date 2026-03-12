#Name: ARUNA MISHRA
#Batch: 2025 PhD
#Assignment-I, Q1

import numpy as np
import matplotlib.pyplot as plt

R0 = 1
I0 = 1
theta = np.linspace(0, 2*np.pi, 400)
r = np.linspace(0.0001, R0, 4000)
dr = r[1] - r[0]

I_a, I_b, I_c = [], [], []

for t in theta:

    j_a = (np.cos(t)**2)/r                                         #Case(a)
    alpha_a = r*(np.cos(t)**2)
    tau_a = np.cumsum(alpha_a)*dr
    tau_total_a = tau_a[-1]
    integrand_a= j_a*np.exp(-tau_a)
    Ia = I0*np.exp(-tau_total_a) + np.sum(integrand_a)*dr
    I_a.append(Ia)


    j_b = np.cos(t)*np.sin(t)*np.ones_like(r)                      #Case(b)
    alpha_b = r*np.exp(-r/R0)
    tau_b = np.cumsum(alpha_b)*dr
    tau_total_b = tau_b[-1]
    integrand_b= j_b*np.exp(-tau_b)
    Ib = I0*np.exp(-tau_total_b) + np.sum(integrand_b)*dr
    I_b.append(Ib)

    j_c = r                                                        #Case(c)
    alpha_c = r*np.log(r/R0)
    tau_c = np.cumsum(alpha_c)*dr
    tau_total_c = tau_c[-1]
    integrand_c= j_c*np.exp(-tau_c)
    Ic = I0*np.exp(-tau_total_c) + np.sum(integrand_c)*dr
    I_c.append(Ic)



I_a = np.array(I_a)
I_b = np.array(I_b)
I_c = np.array(I_c)


fig = plt.figure(figsize=(12,5))

ax1 = fig.add_subplot(131, polar=True)
ax1.plot(theta, I_a)
ax1.set_title("Q1, (a)")

ax2 = fig.add_subplot(132, polar=True)
ax2.plot(theta, I_b)
ax2.set_title("Q1, (b)")

ax3 = fig.add_subplot(133, polar=True)
ax3.plot(theta, I_c)
ax3.set_title("Q1, (c)")

plt.suptitle(r"Variation of Intensity at origin as a function of $\theta$ (Q1)")
plt.show()



