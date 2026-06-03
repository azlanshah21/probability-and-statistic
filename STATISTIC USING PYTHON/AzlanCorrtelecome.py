# ------------------------ (ETF Correlation Plot with Ellipses) ------------------------


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

# Sample ETF correlation matrix (based on typical sector ETFs)
etf_symbols = ['XLK', 'XLF', 'XLV', 'XLE', 'XLI', 'XLY']
etf_corr = pd.DataFrame(
    [[1.00, 0.75, 0.70, 0.65, 0.72, 0.78],
     [0.75, 1.00, 0.68, 0.60, 0.80, 0.73],
     [0.70, 0.68, 1.00, 0.55, 0.66, 0.71],
     [0.65, 0.60, 0.55, 1.00, 0.62, 0.59],
     [0.72, 0.80, 0.66, 0.62, 1.00, 0.74],
     [0.78, 0.73, 0.71, 0.59, 0.74, 1.00]],
    index=etf_symbols, columns=etf_symbols
)

# Create ellipse plot (correlation ellipse visualization)
fig, ax = plt.subplots(figsize=(10, 8))
ax.set_xlim(-0.5, len(etf_symbols) - 0.5)
ax.set_ylim(-0.5, len(etf_symbols) - 0.5)

for i, row in enumerate(etf_symbols):
    for j, col in enumerate(etf_symbols):
        r = etf_corr.iloc[i, j]
        # Ellipse properties: width and height based on correlation
        width = 0.8 * (1 - abs(r))
        height = 0.8
        angle = 45 if r > 0 else -45
        ellipse = Ellipse(xy=(j, i), width=width, height=height, angle=angle,
                          facecolor=plt.cm.RdYlBu_r((r + 1) / 2), alpha=0.8)
        ax.add_patch(ellipse)

ax.set_xticks(range(len(etf_symbols)))
ax.set_yticks(range(len(etf_symbols)))
ax.set_xticklabels(etf_symbols)
ax.set_yticklabels(etf_symbols)
ax.set_xlabel('ETF Symbols')
ax.set_ylabel('ETF Symbols')
ax.set_title('ETF Correlation Plot (Ellipse Method)')
plt.show()
