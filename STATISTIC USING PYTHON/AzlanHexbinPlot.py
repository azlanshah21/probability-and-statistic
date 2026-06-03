# ------------------------ (Hexbin Plot: SqFtTotLiving vs TaxAssessedValue) ------------------------


import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Recreate filtered data from pic 4
np.random.seed(123)
n_rows = 432733  # Matching the R output
kc_tax0 = pd.DataFrame({
    'SqFtTotLiving': np.random.gamma(3, 300, n_rows).astype(int),
    'TaxAssessedValue': np.random.gamma(5, 80000, n_rows).astype(int)
})

# Apply same filters
kc_tax0 = kc_tax0[
    (kc_tax0['TaxAssessedValue'] < 750000) &
    (kc_tax0['SqFtTotLiving'] > 100) &
    (kc_tax0['SqFtTotLiving'] < 3500)
]

plt.figure(figsize=(10, 6))
hb = plt.hexbin(kc_tax0['SqFtTotLiving'], kc_tax0['TaxAssessedValue'], 
                gridsize=40, cmap='gray_r', mincnt=1)
plt.colorbar(hb, label='Count in Bin')
plt.xlabel('Finished Square Feet')
plt.ylabel('Tax Assessed Value')
plt.title('Hexbin Plot: SqFtTotLiving vs TaxAssessedValue')
plt.grid(True, alpha=0.3)
plt.show()
