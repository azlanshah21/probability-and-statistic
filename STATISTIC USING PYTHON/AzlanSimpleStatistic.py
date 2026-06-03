import pandas as pd
import matplotlib.pyplot as plt

# data in the form columns and row
state_data = pd.DataFrame({
    'State': ['Alabama', 'Alaska', 'Arizona', 'Arkansas',
              'California', 'Colorado', 'Connecticut', 'Delaware'],
    'Population': [4779736, 710231, 6392017, 2915918,
                   37253956, 5029196, 3574097, 897934],
    'Murder_rate': [5.7, 5.6, 4.7, 5.6, 4.4, 2.8, 2.4, 5.8]
})

# -------- Mean --------
mean_pop = state_data['Population'].mean()
print(f"Mean: {mean_pop:.0f}")

# -------- Trimmed Mean (10%) --------
population_sorted = sorted(state_data['Population'])

trim_percent = 0.1
n = len(population_sorted)
trim_count = int(n * trim_percent)

trimmed_data = population_sorted[trim_count:n - trim_count]

trimmed_mean_pop = sum(trimmed_data) / len(trimmed_data)

print(f"Trimmed Mean (10%): {trimmed_mean_pop:.0f}")

# -------- Median --------
median_pop = state_data['Population'].median()
print(f"Median: {median_pop:.0f}")

# -------- Weighted Mean --------
weighted_mean = (
    (state_data["Murder_rate"] * state_data["Population"]).sum()
    / state_data["Population"].sum()
)

print(f"Weighted Mean: {weighted_mean:.6f}")

# -------- Weighted Median --------
sorted_data = state_data.sort_values("Murder_rate")

sorted_data["cum_population"] = sorted_data["Population"].cumsum()

half_population = sorted_data["Population"].sum() / 2

weighted_median = sorted_data[
    sorted_data["cum_population"] >= half_population
]["Murder_rate"].iloc[0]

print(f"Weighted Median: {weighted_median}")

# -------- Standard Deviation --------
std_pop = state_data["Population"].std()
print(f"Standard Deviation: {std_pop:.0f}")

# -------- Interquartile Range (IQR) --------
iqr_pop = (
    state_data["Population"].quantile(0.75)
    - state_data["Population"].quantile(0.25)
)

print(f"IQR: {iqr_pop:.0f}")

# -------- Median Absolute Deviation (MAD) --------
mad_pop = (
    state_data["Population"]
    .sub(median_pop)
    .abs()
    .median()
)

print(f"MAD: {mad_pop:.0f}")

# -------- Quantiles of Murder Rate --------
quantiles = state_data["Murder_rate"].quantile(
    [0.05, 0.25, 0.50, 0.75, 0.95]
)

print("\nQuantiles of Murder Rate:")
print(quantiles)

# -------- Boxplot --------
state_data["Population"].div(1000000).plot.box()

plt.ylabel("Population (millions)")
plt.title("Population Boxplot")

plt.show()

# -------- Frequency Table --------

breaks = 10

pop_freq = pd.cut(
    state_data["Population"],
    bins=breaks,
    include_lowest=True
)

print("\nFrequency Table:")
print(pop_freq.value_counts().sort_index())


# -------- Histogram --------

plt.figure()

plt.hist(
    state_data["Population"],
    bins=10
)

plt.xlabel("Population")
plt.ylabel("Frequency")
plt.title("Population Histogram")

plt.show()



# Histogram as density
state_data["Murder_rate"].plot.hist(
    density=True,
    bins=10
)

# Density curve
state_data["Murder_rate"].plot.density(
    linewidth=3
)

plt.xlabel("Murder Rate")
plt.ylabel("Density")
plt.title("Histogram with Density Curve")

plt.show()