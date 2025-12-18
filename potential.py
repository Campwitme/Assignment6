import numpy as np
import matplotlib.pyplot as plt

epsilon_0 = 8.854e-12  
k = 1 / (4 * np.pi * epsilon_0)

q1 = +1.0
q2 = -1.0

r1 = np.array([-0.05, 0.0])  
r2 = np.array([+0.05, 0.0])  

grid_size = 0.2  
step = 0.001  
x = np.arange(-grid_size / 2, grid_size / 2 + step, step)
y = np.arange(-grid_size / 2, grid_size / 2 + step, step)
X, Y = np.meshgrid(x, y)

r1_dist = np.sqrt((X - r1[0]) ** 2 + (Y - r1[1]) ** 2)
r2_dist = np.sqrt((X - r2[0]) ** 2 + (Y - r2[1]) ** 2)

r1_dist[r1_dist < 0.001] = 0.001
r2_dist[r2_dist < 0.001] = 0.001

V1 = k * q1 / r1_dist
V2 = k * q2 / r2_dist
V = V1 + V2

dVdx = (np.roll(V, -1, axis=1) - np.roll(V, 1, axis=1)) / (2 * step)
dVdy = (np.roll(V, -1, axis=0) - np.roll(V, 1, axis=0)) / (2 * step)

Ex = -dVdx
Ey = -dVdy

plt.figure(figsize=(7, 6))
contour = plt.contourf(X, Y, V, levels=100, cmap="seismic")
plt.colorbar(contour, label="Electric Potential (V)")
plt.scatter([r1[0], r2[0]], [r1[1], r2[1]], color="black", s=40)
plt.text(r1[0], r1[1] + 0.01, "+1 C", ha="center", color="white", fontsize=8)
plt.text(r2[0], r2[1] + 0.01, "–1 C", ha="center", color="white", fontsize=8)
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Electric Potential of a Dipole")
plt.axis("equal")
plt.tight_layout()
plt.savefig("potential.png", dpi=300)

plt.figure(figsize=(7, 6))
plt.contour(X, Y, V, levels=50, cmap="gray")
skip = 10 
plt.quiver(X[::skip, ::skip], Y[::skip, ::skip],
           Ex[::skip, ::skip], Ey[::skip, ::skip],
           color="blue", scale=2e7, width=0.002)
plt.scatter([r1[0], r2[0]], [r1[1], r2[1]], color="black", s=40)
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.title("Electric Field Vectors (from Central Differencing)")
plt.axis("equal")
plt.tight_layout()
plt.savefig("electric_field.png", dpi=300)
plt.show()


