import pandas as pd
import matplotlib.pyplot as plt

# Create the data
telecom = pd.DataFrame({
    'T': [1.000, 0.475, 0.328, 0.678, 0.279],
    'CTL': [0.475, 1.000, 0.420, 0.417, 0.287],
    'FTR': [0.328, 0.420, 1.000, 0.287, 0.260],
    'VZ': [0.678, 0.417, 0.287, 1.000, 0.242],
    'LVLT': [0.279, 0.287, 0.260, 0.242, 1.000]
}, index=['T', 'CTL', 'FTR', 'VZ', 'LVLT'])

# Plot T vs VZ
plt.plot(telecom['T'], telecom['VZ'], 'o')  # 'o' creates scatter plot
plt.xlabel("T")
plt.ylabel("VZ")
plt.title("T vs VZ Correlation")
plt.grid(True, alpha=0.3)
plt.show()

# Alternative using pandas scatter plot
telecom.plot.scatter(x='T', y='VZ', title='T vs VZ Correlation')
plt.show()