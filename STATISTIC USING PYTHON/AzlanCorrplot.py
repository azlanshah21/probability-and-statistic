import pandas as pd
import matplotlib.pyplot as plt

# Example data from Table 1-7
stocks = pd.DataFrame({
    "T":    [1.000, 0.475, 0.328, 0.678, 0.279],
    "CTL":  [0.475, 1.000, 0.420, 0.417, 0.287],
    "FTR":  [0.328, 0.420, 1.000, 0.287, 0.260],
    "VZ":   [0.678, 0.417, 0.287, 1.000, 0.242],
    "LVLT": [0.279, 0.287, 0.260, 0.242, 1.000]
})

# Display correlation matrix
print("Correlation Matrix:")
print(stocks)

# Plot correlation matrix
plt.imshow(stocks)

plt.colorbar()
plt.xticks(range(len(stocks.columns)), stocks.columns)
plt.yticks(range(len(stocks.columns)), stocks.columns)

plt.title("Correlation Matrix")
plt.show()