# ------------------------  (Scatter with Density Contours) ------------------------


import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from scipy.stats import gaussian_kde

# Recreate filtered data
np.random.seed(123)
n_rows = 432733
kc_tax0 = pd.DataFrame({
    'SqFtTotLiving': np.random.gamma(3, 300, n_rows).astype(int),
    'TaxAssessedValue': np.random.gamma(5, 80000, n_rows).astype(int)
})
kc_tax0 = kc_tax0[
    (kc_tax0['TaxAssessedValue'] < 750000) &
    (kc_tax0['SqFtTotLiving'] > 100) &
    (kc_tax0['SqFtTotLiving'] < 3500)
]

# Sample for performance (using all points may be slow)
sample_size = min(50000, len(kc_tax0))
kc_tax_sample = kc_tax0.sample(n=sample_size, random_state=42)

plt.figure(figsize=(10, 6))
# Points with low alpha (transparency)
plt.scatter(kc_tax_sample['SqFtTotLiving'], kc_tax_sample['TaxAssessedValue'], 
            alpha=0.1, s=1, color='black')

# Density contours
x = kc_tax_sample['SqFtTotLiving'].values
y = kc_tax_sample['TaxAssessedValue'].values
xy = np.vstack([x, y])
z = gaussian_kde(xy)(xy)

# Create contour plot
x_grid = np.linspace(x.min(), x.max(), 100)
y_grid = np.linspace(y.min(), y.max(), 100)
X, Y = np.meshgrid(x_grid, y_grid)
positions = np.vstack([X.ravel(), Y.ravel()])
Z = gaussian_kde(xy)(positions).reshape(X.shape)

plt.contour(X, Y, Z, levels=5, colors='white', linewidths=0.8)
plt.xlabel('Finished Square Feet')
plt.ylabel('Tax Assessed Value')
plt.title('Scatter Plot with Density Contours')
plt.grid(True, alpha=0.3)
plt.show()
