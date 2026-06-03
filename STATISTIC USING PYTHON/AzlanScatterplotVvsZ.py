# ------------------------ (Scatter Plot: T vs VZ) ------------------------


import matplotlib.pyplot as plt

# Data from pic 1 correlation matrix (T and VZ columns/rows)
# T and VZ are two telecom stocks
t_returns = [1.000, 0.475, 0.328, 0.678, 0.279]  # T correlations with all
vz_returns = [0.678, 0.417, 0.287, 1.000, 0.242]  # VZ correlations with all

# Create synthetic return data based on correlation
import numpy as np
np.random.seed(42)
n_points = 50
mean = [0, 0]
cov = [[1, 0.678], [0.678, 1]]  # correlation between T and VZ is 0.678
returns = np.random.multivariate_normal(mean, cov, n_points)
t_scatter = returns[:, 0]
vz_scatter = returns[:, 1]

plt.figure(figsize=(8, 6))
plt.scatter(t_scatter, vz_scatter, alpha=0.6, edgecolors='black', linewidth=0.5)
plt.xlabel('T (Telecom Stock Returns)')
plt.ylabel('VZ (Verizon Returns)')
plt.title('Scatter Plot: T vs VZ')
plt.axhline(y=0, color='gray', linestyle='--', alpha=0.5)
plt.axvline(x=0, color='gray', linestyle='--', alpha=0.5)
plt.grid(True, alpha=0.3)
plt.show()
