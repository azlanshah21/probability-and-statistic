import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from matplotlib.colors import LinearSegmentedColormap
import seaborn as sns

# Input the correlation data from Table 1-7
correlation_data = {
    'T': [1.000, 0.475, 0.328, 0.678, 0.279],
    'CTL': [0.475, 1.000, 0.420, 0.417, 0.287],
    'FTR': [0.328, 0.420, 1.000, 0.287, 0.260],
    'VZ': [0.678, 0.417, 0.287, 1.000, 0.242],
    'LVLT': [0.279, 0.287, 0.260, 0.242, 1.000]
}

# Create DataFrame
telecom_corr = pd.DataFrame(correlation_data, 
                             index=['T', 'CTL', 'FTR', 'VZ', 'LVLT'])

print("Telecommunications Stock Correlation Matrix:")
print(telecom_corr)
print("\n" + "="*60 + "\n")

# Method 1: Using corrplot with ellipses style (similar to R's corrplot)
def corrplot_ellipses_python(corr_matrix, title="Telecom Stock Correlations"):
    """
    Creates a correlation plot with ellipses similar to R's corrplot
    """
    n = len(corr_matrix)
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Create custom colormap from blue to white to red
    colors = ['darkblue', 'blue', 'lightblue', 'white', 'lightcoral', 'red', 'darkred']
    cmap = LinearSegmentedColormap.from_list('custom_cmap', colors, N=100)
    
    # Create ellipse for each cell
    for i in range(n):
        for j in range(n):
            corr_value = corr_matrix.iloc[i, j]
            
            # Determine ellipse parameters
            # For positive correlation: ellipse oriented at 45 degrees
            # For negative correlation: ellipse oriented at -45 degrees
            # The width represents the strength of correlation
            if corr_value >= 0:
                angle = 45
                width = corr_value * 0.8
                color_val = corr_value
            else:
                angle = -45
                width = abs(corr_value) * 0.8
                color_val = corr_value
            
            height = 0.3
            
            # Position the ellipse (center of each cell)
            x = j
            y = n - i - 1
            
            # Create ellipse
            ellipse = Ellipse((x, y), width, height, angle=angle,
                            facecolor=cmap((color_val + 1) / 2),
                            edgecolor='gray',
                            alpha=0.8,
                            linewidth=0.5)
            ax.add_patch(ellipse)
            
            # Add correlation value text
            ax.text(x, y, f'{corr_value:.3f}', 
                   ha='center', va='center', 
                   fontsize=9, fontweight='bold',
                   color='black' if abs(corr_value) < 0.6 else 'white')
    
    # Set labels and formatting
    ax.set_xticks(range(n))
    ax.set_yticks(range(n))
    ax.set_xticklabels(corr_matrix.columns, fontsize=11)
    ax.set_yticklabels(corr_matrix.index[::-1], fontsize=11)
    ax.set_xlim(-0.5, n-0.5)
    ax.set_ylim(-0.5, n-0.5)
    
    # Add title
    ax.set_title(title, fontsize=14, fontweight='bold', pad=20)
    
    # Add colorbar
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(-1, 1))
    sm.set_array([])
    cbar = plt.colorbar(sm, ax=ax, shrink=0.8)
    cbar.set_label('Correlation', fontsize=10)
    
    # Add grid lines
    for i in range(n+1):
        ax.axhline(i-0.5, color='gray', linewidth=0.5, alpha=0.3)
        ax.axvline(i-0.5, color='gray', linewidth=0.5, alpha=0.3)
    
    plt.tight_layout()
    plt.show()

# Method 2: Using seaborn heatmap (alternative visualization)
def seaborn_heatmap(corr_matrix):
    """
    Creates a heatmap visualization of the correlation matrix
    """
    plt.figure(figsize=(10, 8))
    
    # Create mask for upper triangle
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
    
    # Create heatmap
    sns.heatmap(corr_matrix, 
                mask=mask,
                annot=True, 
                fmt='.3f',
                cmap='RdBu_r',
                center=0,
                square=True,
                linewidths=1,
                cbar_kws={"shrink": 0.8, "label": "Correlation"},
                annot_kws={'size': 10, 'weight': 'bold'})
    
    plt.title('Telecommunications Stock Correlations', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.show()

# Method 3: Using matplotlib imshow (another alternative)
def matplotlib_imshow(corr_matrix):
    """
    Creates correlation plot using imshow
    """
    fig, ax = plt.subplots(figsize=(10, 8))
    
    # Create the correlation plot
    im = ax.imshow(corr_matrix, cmap='RdBu_r', vmin=-1, vmax=1, aspect='auto')
    
    # Add correlation values as text
    for i in range(len(corr_matrix)):
        for j in range(len(corr_matrix)):
            text = ax.text(j, i, f'{corr_matrix.iloc[i, j]:.3f}',
                          ha="center", va="center", 
                          color="white" if abs(corr_matrix.iloc[i, j]) > 0.5 else "black",
                          fontsize=10, fontweight='bold')
    
    # Set labels
    ax.set_xticks(range(len(corr_matrix.columns)))
    ax.set_yticks(range(len(corr_matrix.index)))
    ax.set_xticklabels(corr_matrix.columns)
    ax.set_yticklabels(corr_matrix.index)
    
    # Rotate x-axis labels
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
    
    # Add colorbar
    cbar = ax.figure.colorbar(im, ax=ax, shrink=0.8)
    cbar.set_label('Correlation', fontsize=10)
    
    # Add title
    ax.set_title('Telecommunications Stock Correlation Matrix', 
                 fontsize=14, fontweight='bold', pad=20)
    
    plt.tight_layout()
    plt.show()

# Display the correlation matrix with different visualizations
print("Visualization 1: R-style Corrplot with Ellipses")
print("-" * 50)
corrplot_ellipses_python(telecom_corr, "Telecom Stock Correlations (Ellipse Method)")

print("\nVisualization 2: Seaborn Heatmap")
print("-" * 50)
seaborn_heatmap(telecom_corr)

print("\nVisualization 3: Matplotlib Imshow")
print("-" * 50)
matplotlib_imshow(telecom_corr)

# Additional analysis: Find strongest correlations
print("\n" + "="*60)
print("Additional Analysis:")
print("="*60)

# Find the strongest positive correlation (excluding diagonal)
corr_no_diag = telecom_corr.where(~np.eye(telecom_corr.shape[0], dtype=bool))
max_corr = corr_no_diag.max().max()
max_corr_pair = corr_no_diag.stack()[corr_no_diag.stack() == max_corr].index[0]
print(f"Strongest positive correlation: {max_corr:.3f} between {max_corr_pair[0]} and {max_corr_pair[1]}")

# Find the weakest correlation
min_corr = corr_no_diag.min().min()
min_corr_pair = corr_no_diag.stack()[corr_no_diag.stack() == min_corr].index[0]
print(f"Weakest correlation: {min_corr:.3f} between {min_corr_pair[0]} and {min_corr_pair[1]}")

# Calculate average correlation (excluding diagonal)
avg_corr = corr_no_diag.values[np.triu_indices_from(corr_no_diag.values, k=1)].mean()
print(f"Average correlation among telecom stocks: {avg_corr:.3f}")


