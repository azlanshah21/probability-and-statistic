import pandas as pd
import matplotlib.pyplot as plt

# Data from the table
dfw = pd.Series({
    "Carrier": 23.02,
    "ATC": 30.40,
    "Weather": 4.03,
    "Security": 0.12,
    "Inbound": 42.43
})

# Bar chart
dfw.plot.bar()

plt.ylabel("Percentage")
plt.title("Percentage of Delays by Cause")
plt.show()