# ------------------------ (Filtering KC Tax Data) ------------------------


import pandas as pd
import numpy as np

# Create synthetic King County tax data matching the description
np.random.seed(123)
n_rows = 500000
kc_tax = pd.DataFrame({
    'TaxAssessedValue': np.random.gamma(5, 80000, n_rows).astype(int),
    'SqFtTotLiving': np.random.gamma(3, 300, n_rows).astype(int)
})

# Apply filters as in R code
kc_tax0 = kc_tax[
    (kc_tax['TaxAssessedValue'] < 750000) &
    (kc_tax['SqFtTotLiving'] > 100) &
    (kc_tax['SqFtTotLiving'] < 3500)
]

print(f"Original rows: {len(kc_tax)}")
print(f"Filtered rows (kc_tax0): {len(kc_tax0)}")
print(f"\nFiltered data summary:")
print(kc_tax0.describe().round(0))
