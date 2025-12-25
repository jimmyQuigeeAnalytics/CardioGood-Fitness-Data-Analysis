"""
Create visualizations for CardioGood Fitness analysis
"""
import os
os.environ['MPLBACKEND'] = 'Agg'
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Set style (no gridlines, 300 DPI)
plt.rcParams['figure.dpi'] = 300
plt.rcParams['axes.grid'] = False

# Load data
df = pd.read_csv('CardioGoodFitness.csv')

def create_distribution_plots():
    """Create distribution plots for all variables"""
    fig, axes = plt.subplots(3, 3, figsize=(18, 15))
    fig.suptitle('Distribution of Variables', fontsize=16, fontweight='bold')

    # Product distribution
    product_counts = df['Product'].value_counts()
    product_counts.plot(kind='bar', ax=axes[0, 0], color='steelblue')
    axes[0, 0].set_title('Product Distribution')
    axes[0, 0].set_xlabel('Product')
    axes[0, 0].set_ylabel('Count')
    axes[0, 0].grid(False)
    axes[0, 0].tick_params(axis='x', rotation=45)
    # Add data labels
    for i, v in enumerate(product_counts.values):
        axes[0, 0].text(i, v + 1, str(v), ha='center', va='bottom', fontsize=9)

    # Gender distribution
    gender_counts = df['Gender'].value_counts()
    gender_counts.plot(kind='bar', ax=axes[0, 1], color='coral')
    axes[0, 1].set_title('Gender Distribution')
    axes[0, 1].set_xlabel('Gender')
    axes[0, 1].set_ylabel('Count')
    axes[0, 1].grid(False)
    # Add data labels
    for i, v in enumerate(gender_counts.values):
        axes[0, 1].text(i, v + 2, str(v), ha='center', va='bottom', fontsize=9)

    # Marital Status distribution
    marital_counts = df['MaritalStatus'].value_counts()
    marital_counts.plot(kind='bar', ax=axes[0, 2], color='lightgreen')
    axes[0, 2].set_title('Marital Status Distribution')
    axes[0, 2].set_xlabel('Marital Status')
    axes[0, 2].set_ylabel('Count')
    axes[0, 2].grid(False)
    # Add data labels
    for i, v in enumerate(marital_counts.values):
        axes[0, 2].text(i, v + 2, str(v), ha='center', va='bottom', fontsize=9)

    # Age distribution
    axes[1, 0].hist(df['Age'], bins=20, color='steelblue', edgecolor='black')
    axes[1, 0].set_title('Age Distribution')
    axes[1, 0].set_xlabel('Age (years)')
    axes[1, 0].set_ylabel('Frequency')
    axes[1, 0].grid(False)
    axes[1, 0].grid(False)

    # Education distribution
    axes[1, 1].hist(df['Education'], bins=range(12, 22), color='coral', edgecolor='black')
    axes[1, 1].set_title('Education Distribution')
    axes[1, 1].set_xlabel('Education (years)')
    axes[1, 1].set_ylabel('Frequency')
    axes[1, 1].grid(False)
    axes[1, 1].grid(False)

    # Usage distribution
    axes[1, 2].hist(df['Usage'], bins=range(1, 8), color='lightgreen', edgecolor='black')
    axes[1, 2].set_title('Usage Distribution (times/week)')
    axes[1, 2].set_xlabel('Usage')
    axes[1, 2].set_ylabel('Frequency')
    axes[1, 2].grid(False)
    axes[1, 2].grid(False)

    # Fitness distribution
    axes[2, 0].hist(df['Fitness'], bins=range(1, 7), color='steelblue', edgecolor='black')
    axes[2, 0].set_title('Fitness Distribution (1-5 scale)')
    axes[2, 0].set_xlabel('Fitness Level')
    axes[2, 0].set_ylabel('Frequency')
    axes[2, 0].grid(False)
    axes[2, 0].grid(False)

    # Income distribution
    axes[2, 1].hist(df['Income'], bins=30, color='coral', edgecolor='black')
    axes[2, 1].set_title('Income Distribution')
    axes[2, 1].set_xlabel('Income ($)')
    axes[2, 1].set_ylabel('Frequency')
    axes[2, 1].grid(False)
    axes[2, 1].grid(False)

    # Miles distribution
    axes[2, 2].hist(df['Miles'], bins=30, color='lightgreen', edgecolor='black')
    axes[2, 2].set_title('Miles Distribution (miles/week)')
    axes[2, 2].set_xlabel('Miles')
    axes[2, 2].set_ylabel('Frequency')
    axes[2, 2].grid(False)
    axes[2, 2].grid(False)

    plt.tight_layout()
    # plt.savefig('outputs/variable_distributions.png', dpi=300, bbox_inches='tight')  # Uncomment to save
    plt.close()
    print("✓ Created variable_distributions plot (display only)")

def create_gender_product_plots():
    """Create plots for product distribution by gender"""
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    gender_product_count = pd.crosstab(df['Gender'], df['Product'])
    gender_product_pct = pd.crosstab(df['Gender'], df['Product'], normalize='index') * 100

    # Count plot
    gender_product_count.plot(kind='bar', ax=axes[0], color=['#3498db', '#e74c3c', '#2ecc71'])
    axes[0].set_title('Product Distribution by Gender (Count)', fontweight='bold')
    axes[0].set_xlabel('Gender')
    axes[0].set_ylabel('Count')
    axes[0].grid(False)
    axes[0].legend(title='Product')
    axes[0].tick_params(axis='x', rotation=0)
    # Add data labels
    for container in axes[0].containers:
        axes[0].bar_label(container, fmt='%d', label_type='edge', fontsize=8)

    # Percentage plot
    gender_product_pct.plot(kind='bar', ax=axes[1], stacked=True, color=['#3498db', '#e74c3c', '#2ecc71'])
    axes[1].set_title('Product Distribution by Gender (Percentage)', fontweight='bold')
    axes[1].set_xlabel('Gender')
    axes[1].set_ylabel('Percentage (%)')
    axes[1].grid(False)
    axes[1].legend(title='Product')
    axes[1].tick_params(axis='x', rotation=0)
    # Add data labels for stacked bars (show percentages on top segments)
    for i, container in enumerate(axes[1].containers):
        labels = [f'{v:.1f}%' if v > 5 else '' for v in container.datavalues]
        axes[1].bar_label(container, labels=labels, label_type='center', fontsize=8)

    plt.tight_layout()
    # plt.savefig('outputs/product_by_gender.png', dpi=300, bbox_inches='tight')  # Uncomment to save
    plt.close()
    print("✓ Created product_by_gender plot (display only)")

def create_marital_product_plots():
    """Create plots for product distribution by marital status"""
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    marital_product_count = pd.crosstab(df['MaritalStatus'], df['Product'])
    marital_product_pct = pd.crosstab(df['MaritalStatus'], df['Product'], normalize='index') * 100

    # Count plot
    marital_product_count.plot(kind='bar', ax=axes[0], color=['#3498db', '#e74c3c', '#2ecc71'])
    axes[0].set_title('Product Distribution by Marital Status (Count)', fontweight='bold')
    axes[0].set_xlabel('Marital Status')
    axes[0].set_ylabel('Count')
    axes[0].grid(False)
    axes[0].legend(title='Product')
    axes[0].tick_params(axis='x', rotation=0)
    # Add data labels
    for container in axes[0].containers:
        axes[0].bar_label(container, fmt='%d', label_type='edge', fontsize=8)

    # Percentage plot
    marital_product_pct.plot(kind='bar', ax=axes[1], stacked=True, color=['#3498db', '#e74c3c', '#2ecc71'])
    axes[1].set_title('Product Distribution by Marital Status (Percentage)', fontweight='bold')
    axes[1].set_xlabel('Marital Status')
    axes[1].set_ylabel('Percentage (%)')
    axes[1].grid(False)
    axes[1].legend(title='Product')
    axes[1].tick_params(axis='x', rotation=0)
    # Add data labels for stacked bars (show percentages on top segments)
    for i, container in enumerate(axes[1].containers):
        labels = [f'{v:.1f}%' if v > 5 else '' for v in container.datavalues]
        axes[1].bar_label(container, labels=labels, label_type='center', fontsize=8)

    plt.tight_layout()
    # plt.savefig('outputs/product_by_marital_status.png', dpi=300, bbox_inches='tight')  # Uncomment to save
    plt.close()
    print("✓ Created product_by_marital_status plot (display only)")

def create_correlation_plot():
    """Create correlation matrix heatmap"""
    numerical_df = df[['Age', 'Education', 'Usage', 'Fitness', 'Income', 'Miles']]
    correlation_matrix = numerical_df.corr()
    
    fig, ax = plt.subplots(figsize=(10, 8))
    im = ax.imshow(correlation_matrix, cmap='coolwarm', aspect='auto', vmin=-1, vmax=1)
    ax.set_xticks(range(len(correlation_matrix.columns)))
    ax.set_yticks(range(len(correlation_matrix.columns)))
    ax.set_xticklabels(correlation_matrix.columns, rotation=45, ha='right')
    ax.set_yticklabels(correlation_matrix.columns)
    for i in range(len(correlation_matrix.columns)):
        for j in range(len(correlation_matrix.columns)):
            text = ax.text(j, i, f'{correlation_matrix.iloc[i, j]:.3f}',
                         ha="center", va="center", color="black", fontsize=9)
    plt.colorbar(im, ax=ax, shrink=0.8)
    ax.set_title('Correlation Matrix of Numerical Variables', fontsize=14, fontweight='bold')
    ax.grid(False)
    plt.tight_layout()
    # plt.savefig('outputs/correlation_matrix.png', dpi=300, bbox_inches='tight')  # Uncomment to save
    plt.close()
    print("✓ Created correlation_matrix plot (display only)")

def create_miles_plots():
    """Create plots for miles distribution by product"""
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))

    products = df['Product'].unique()
    colors = ['#3498db', '#e74c3c', '#2ecc71']
    
    # Box plot
    data_list = [df[df['Product'] == p]['Miles'].values for p in products]
    bp = axes[0, 0].boxplot(data_list, labels=products, patch_artist=True)
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
    axes[0, 0].set_title('Miles Distribution by Product (Box Plot)', fontweight='bold')
    axes[0, 0].set_xlabel('Product')
    axes[0, 0].set_ylabel('Miles')
    axes[0, 0].grid(False)

    # Histogram
    for i, product in enumerate(products):
        axes[0, 1].hist(df[df['Product'] == product]['Miles'], alpha=0.6, 
                       label=product, bins=20, color=colors[i])
    axes[0, 1].set_title('Miles Distribution by Product (Histogram)', fontweight='bold')
    axes[0, 1].set_xlabel('Miles')
    axes[0, 1].set_ylabel('Frequency')
    axes[0, 1].grid(False)
    axes[0, 1].legend()

    # Bar plot of means
    means = df.groupby('Product')['Miles'].mean()
    stds = df.groupby('Product')['Miles'].std()
    bars = axes[1, 0].bar(products, means, yerr=stds, color=colors, alpha=0.7, capsize=5)
    axes[1, 0].set_title('Average Miles by Product (with Std Dev)', fontweight='bold')
    axes[1, 0].set_xlabel('Product')
    axes[1, 0].set_ylabel('Average Miles')
    axes[1, 0].grid(False)
    # Add data labels
    for i, (bar, mean_val) in enumerate(zip(bars, means.values)):
        axes[1, 0].text(bar.get_x() + bar.get_width()/2, mean_val + stds.values[i] + 5, 
                       f'{mean_val:.1f}', ha='center', va='bottom', fontsize=9, fontweight='bold')

    # Density plot (using histogram with density)
    for i, product in enumerate(products):
        product_miles = df[df['Product'] == product]['Miles']
        axes[1, 1].hist(product_miles, bins=30, alpha=0.5, label=product, 
                       density=True, color=colors[i])
    axes[1, 1].set_title('Miles Distribution by Product (Density Plot)', fontweight='bold')
    axes[1, 1].set_xlabel('Miles')
    axes[1, 1].set_ylabel('Density')
    axes[1, 1].grid(False)
    axes[1, 1].legend()

    plt.tight_layout()
    # plt.savefig('outputs/miles_by_product.png', dpi=300, bbox_inches='tight')  # Uncomment to save
    plt.close()
    print("✓ Created miles_by_product plot (display only)")

def create_profile_comparison():
    """Create comparison plots across products"""
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Customer Profile Comparison Across Products', fontsize=16, fontweight='bold')

    products = ['TM195', 'TM498', 'TM798']
    
    # Age comparison
    age_data = [df[df['Product'] == p]['Age'] for p in products]
    bp = axes[0, 0].boxplot(age_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#3498db')
    axes[0, 0].set_title('Age Distribution')
    axes[0, 0].set_ylabel('Age (years)')
    axes[0, 0].grid(False)

    # Income comparison
    income_data = [df[df['Product'] == p]['Income'] for p in products]
    bp = axes[0, 1].boxplot(income_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#e74c3c')
    axes[0, 1].set_title('Income Distribution')
    axes[0, 1].set_ylabel('Income ($)')
    axes[0, 1].grid(False)

    # Miles comparison
    miles_data = [df[df['Product'] == p]['Miles'] for p in products]
    bp = axes[0, 2].boxplot(miles_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#2ecc71')
    axes[0, 2].set_title('Miles Distribution')
    axes[0, 2].set_ylabel('Miles')
    axes[0, 2].grid(False)

    # Education comparison
    edu_data = [df[df['Product'] == p]['Education'] for p in products]
    bp = axes[1, 0].boxplot(edu_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#9b59b6')
    axes[1, 0].set_title('Education Distribution')
    axes[1, 0].set_ylabel('Education (years)')
    axes[1, 0].grid(False)

    # Usage comparison
    usage_data = [df[df['Product'] == p]['Usage'] for p in products]
    bp = axes[1, 1].boxplot(usage_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#f39c12')
    axes[1, 1].set_title('Usage Distribution')
    axes[1, 1].set_ylabel('Usage (times/week)')
    axes[1, 1].grid(False)

    # Fitness comparison
    fitness_data = [df[df['Product'] == p]['Fitness'] for p in products]
    bp = axes[1, 2].boxplot(fitness_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#1abc9c')
    axes[1, 2].set_title('Fitness Distribution')
    axes[1, 2].set_ylabel('Fitness Level (1-5)')
    axes[1, 2].grid(False)

    plt.tight_layout()
    # plt.savefig('outputs/product_profiles_comparison.png', dpi=300, bbox_inches='tight')  # Uncomment to save
    plt.close()
    print("✓ Created product_profiles_comparison plot (display only)")

if __name__ == "__main__":
    print("Creating visualizations...")
    try:
        create_distribution_plots()
        create_gender_product_plots()
        create_marital_product_plots()
        create_correlation_plot()
        create_miles_plots()
        create_profile_comparison()
        print("\nAll visualizations created successfully!")
    except Exception as e:
        print(f"Error creating plots: {e}")
        import traceback
        traceback.print_exc()

