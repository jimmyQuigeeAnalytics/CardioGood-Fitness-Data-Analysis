"""
Comprehensive Analysis of CardioGood Fitness Treadmill Customer Data
====================================================================
This script performs descriptive analysis to create customer profiles 
for each CardioGood Fitness treadmill product line.
"""

import pandas as pd
import numpy as np
import os
os.environ['MPLBACKEND'] = 'Agg'  # Set before importing pyplot
import matplotlib.pyplot as plt
try:
    import seaborn as sns
    sns.set_style("whitegrid")
    SEABORN_AVAILABLE = True
except:
    SEABORN_AVAILABLE = False

from scipy import stats
from scipy.stats import chi2_contingency, f_oneway
import warnings
warnings.filterwarnings('ignore')

# Set matplotlib parameters
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

# Load the dataset
print("="*80)
print("CARDIOGOOD FITNESS CUSTOMER DATA ANALYSIS")
print("="*80)
print("\nLoading data...")
df = pd.read_csv('CardioGoodFitness.csv')

# Display basic information
print(f"\nDataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print("\nFirst few rows:")
print(df.head())
print("\nDataset Info:")
df.info()
print("\nSummary Statistics:")
print(df.describe(include='all'))
print("\nMissing Values:")
print(df.isnull().sum())

# =============================================================================
# QUESTION 1: What are the different types of variables in the data?
# =============================================================================
print("\n" + "="*80)
print("QUESTION 1: What are the different types of variables in the data?")
print("="*80)

variable_types = {
    'Categorical (Nominal)': ['Product', 'Gender', 'MaritalStatus'],
    'Numerical (Discrete)': ['Age', 'Education', 'Usage', 'Fitness'],
    'Numerical (Continuous)': ['Income', 'Miles']
}

for var_type, variables in variable_types.items():
    print(f"\n{var_type}:")
    for var in variables:
        print(f"  - {var}")

print("\nDetailed Variable Types:")
print(df.dtypes)

# =============================================================================
# QUESTION 2: What is the distribution of different variables in the data?
# =============================================================================
print("\n" + "="*80)
print("QUESTION 2: What is the distribution of different variables in the data?")
print("="*80)

# Categorical variables distribution
print("\n--- Categorical Variables Distribution ---")
for col in ['Product', 'Gender', 'MaritalStatus']:
    print(f"\n{col}:")
    print(df[col].value_counts())
    print(f"Percentage distribution:")
    print(df[col].value_counts(normalize=True) * 100)

# Numerical variables distribution
print("\n--- Numerical Variables Distribution ---")
numerical_cols = ['Age', 'Education', 'Usage', 'Fitness', 'Income', 'Miles']
for col in numerical_cols:
    print(f"\n{col}:")
    print(f"  Mean: {df[col].mean():.2f}")
    print(f"  Median: {df[col].median():.2f}")
    print(f"  Std Dev: {df[col].std():.2f}")
    print(f"  Min: {df[col].min()}")
    print(f"  Max: {df[col].max()}")
    print(f"  Skewness: {df[col].skew():.2f}")

# Create distribution plots
try:
    fig, axes = plt.subplots(3, 3, figsize=(18, 15))
    fig.suptitle('Distribution of Variables', fontsize=16, fontweight='bold')

    # Product distribution
    df['Product'].value_counts().plot(kind='bar', ax=axes[0, 0], color='steelblue')
    axes[0, 0].set_title('Product Distribution')
    axes[0, 0].set_xlabel('Product')
    axes[0, 0].set_ylabel('Count')
    axes[0, 0].tick_params(axis='x', rotation=45)

    # Gender distribution
    df['Gender'].value_counts().plot(kind='bar', ax=axes[0, 1], color='coral')
    axes[0, 1].set_title('Gender Distribution')
    axes[0, 1].set_xlabel('Gender')
    axes[0, 1].set_ylabel('Count')

    # Marital Status distribution
    df['MaritalStatus'].value_counts().plot(kind='bar', ax=axes[0, 2], color='lightgreen')
    axes[0, 2].set_title('Marital Status Distribution')
    axes[0, 2].set_xlabel('Marital Status')
    axes[0, 2].set_ylabel('Count')

    # Age distribution
    axes[1, 0].hist(df['Age'], bins=20, color='steelblue', edgecolor='black')
    axes[1, 0].set_title('Age Distribution')
    axes[1, 0].set_xlabel('Age (years)')
    axes[1, 0].set_ylabel('Frequency')

    # Education distribution
    axes[1, 1].hist(df['Education'], bins=range(12, 22), color='coral', edgecolor='black')
    axes[1, 1].set_title('Education Distribution')
    axes[1, 1].set_xlabel('Education (years)')
    axes[1, 1].set_ylabel('Frequency')

    # Usage distribution
    axes[1, 2].hist(df['Usage'], bins=range(1, 8), color='lightgreen', edgecolor='black')
    axes[1, 2].set_title('Usage Distribution (times/week)')
    axes[1, 2].set_xlabel('Usage')
    axes[1, 2].set_ylabel('Frequency')

    # Fitness distribution
    axes[2, 0].hist(df['Fitness'], bins=range(1, 7), color='steelblue', edgecolor='black')
    axes[2, 0].set_title('Fitness Distribution (1-5 scale)')
    axes[2, 0].set_xlabel('Fitness Level')
    axes[2, 0].set_ylabel('Frequency')

    # Income distribution
    axes[2, 1].hist(df['Income'], bins=30, color='coral', edgecolor='black')
    axes[2, 1].set_title('Income Distribution')
    axes[2, 1].set_xlabel('Income ($)')
    axes[2, 1].set_ylabel('Frequency')

    # Miles distribution
    axes[2, 2].hist(df['Miles'], bins=30, color='lightgreen', edgecolor='black')
    axes[2, 2].set_title('Miles Distribution (miles/week)')
    axes[2, 2].set_xlabel('Miles')
    axes[2, 2].set_ylabel('Frequency')

    plt.tight_layout()
    plt.savefig('variable_distributions.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n✓ Distribution plots saved as 'variable_distributions.png'")
except Exception as e:
    print(f"\nWarning: Could not create distribution plots: {e}")

# =============================================================================
# QUESTION 3: Which product is more popular among males or females?
# =============================================================================
print("\n" + "="*80)
print("QUESTION 3: Which product is more popular among males or females?")
print("="*80)

gender_product = pd.crosstab(df['Gender'], df['Product'], margins=True)
print("\nProduct distribution by Gender (Count):")
print(gender_product)

gender_product_pct = pd.crosstab(df['Gender'], df['Product'], normalize='index') * 100
print("\nProduct distribution by Gender (Percentage):")
print(gender_product_pct.round(2))

# Visualize
try:
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    # Count plot
    gender_product_count = pd.crosstab(df['Gender'], df['Product'])
    gender_product_count.plot(kind='bar', ax=axes[0], color=['#3498db', '#e74c3c', '#2ecc71'])
    axes[0].set_title('Product Distribution by Gender (Count)', fontweight='bold')
    axes[0].set_xlabel('Gender')
    axes[0].set_ylabel('Count')
    axes[0].legend(title='Product')
    axes[0].tick_params(axis='x', rotation=0)

    # Percentage plot
    gender_product_pct.plot(kind='bar', ax=axes[1], stacked=True, color=['#3498db', '#e74c3c', '#2ecc71'])
    axes[1].set_title('Product Distribution by Gender (Percentage)', fontweight='bold')
    axes[1].set_xlabel('Gender')
    axes[1].set_ylabel('Percentage (%)')
    axes[1].legend(title='Product')
    axes[1].tick_params(axis='x', rotation=0)

    plt.tight_layout()
    plt.savefig('product_by_gender.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n✓ Product by Gender plots saved as 'product_by_gender.png'")
except Exception as e:
    print(f"\nWarning: Could not create gender plots: {e}")

# =============================================================================
# QUESTION 4: Is the product purchase affected by the marital status?
# =============================================================================
print("\n" + "="*80)
print("QUESTION 4: Is the product purchase affected by the marital status?")
print("="*80)

marital_product = pd.crosstab(df['MaritalStatus'], df['Product'], margins=True)
print("\nProduct distribution by Marital Status (Count):")
print(marital_product)

marital_product_pct = pd.crosstab(df['MaritalStatus'], df['Product'], normalize='index') * 100
print("\nProduct distribution by Marital Status (Percentage):")
print(marital_product_pct.round(2))

# Visualize
try:
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    # Count plot
    marital_product_count = pd.crosstab(df['MaritalStatus'], df['Product'])
    marital_product_count.plot(kind='bar', ax=axes[0], color=['#3498db', '#e74c3c', '#2ecc71'])
    axes[0].set_title('Product Distribution by Marital Status (Count)', fontweight='bold')
    axes[0].set_xlabel('Marital Status')
    axes[0].set_ylabel('Count')
    axes[0].legend(title='Product')
    axes[0].tick_params(axis='x', rotation=0)

    # Percentage plot
    marital_product_pct.plot(kind='bar', ax=axes[1], stacked=True, color=['#3498db', '#e74c3c', '#2ecc71'])
    axes[1].set_title('Product Distribution by Marital Status (Percentage)', fontweight='bold')
    axes[1].set_xlabel('Marital Status')
    axes[1].set_ylabel('Percentage (%)')
    axes[1].legend(title='Product')
    axes[1].tick_params(axis='x', rotation=0)

    plt.tight_layout()
    plt.savefig('product_by_marital_status.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n✓ Product by Marital Status plots saved as 'product_by_marital_status.png'")
except Exception as e:
    print(f"\nWarning: Could not create marital status plots: {e}")

# Statistical test (Chi-square test)
try:
    chi2, p_value, dof, expected = chi2_contingency(pd.crosstab(df['MaritalStatus'], df['Product']))
    print(f"\nChi-square test for Marital Status and Product:")
    print(f"  Chi-square statistic: {chi2:.4f}")
    print(f"  p-value: {p_value:.4f}")
    print(f"  Degrees of freedom: {dof}")
    if p_value < 0.05:
        print("  Result: There is a significant association (p < 0.05)")
    else:
        print("  Result: No significant association (p >= 0.05)")
except Exception as e:
    print(f"\nWarning: Could not perform chi-square test: {e}")

# =============================================================================
# QUESTION 5: Is there a significant correlation among some of the variables?
# =============================================================================
print("\n" + "="*80)
print("QUESTION 5: Is there a significant correlation among some of the variables?")
print("="*80)

# Select numerical variables for correlation
numerical_df = df[['Age', 'Education', 'Usage', 'Fitness', 'Income', 'Miles']]
correlation_matrix = numerical_df.corr()
print("\nCorrelation Matrix:")
print(correlation_matrix.round(3))

# Visualize correlation matrix
try:
    fig, ax = plt.subplots(figsize=(10, 8))
    if SEABORN_AVAILABLE:
        mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
        sns.heatmap(correlation_matrix, annot=True, fmt='.3f', cmap='coolwarm', 
                    center=0, square=True, linewidths=1, cbar_kws={"shrink": 0.8}, mask=mask, ax=ax)
    else:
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
    plt.tight_layout()
    plt.savefig('correlation_matrix.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n✓ Correlation matrix saved as 'correlation_matrix.png'")
except Exception as e:
    print(f"\nWarning: Could not create correlation plot: {e}")

# Identify strong correlations (|r| > 0.5)
print("\nStrong Correlations (|r| > 0.5):")
for i in range(len(correlation_matrix.columns)):
    for j in range(i+1, len(correlation_matrix.columns)):
        corr_val = correlation_matrix.iloc[i, j]
        if abs(corr_val) > 0.5:
            print(f"  {correlation_matrix.columns[i]} - {correlation_matrix.columns[j]}: {corr_val:.3f}")

# =============================================================================
# QUESTION 6: What is the distribution of the average number of miles for each product?
# =============================================================================
print("\n" + "="*80)
print("QUESTION 6: What is the distribution of the average number of miles for each product?")
print("="*80)

miles_by_product = df.groupby('Product')['Miles'].describe()
print("\nMiles distribution by Product:")
print(miles_by_product)

# Visualize
try:
    fig, axes = plt.subplots(2, 2, figsize=(15, 12))

    # Box plot
    products = df['Product'].unique()
    data_list = [df[df['Product'] == p]['Miles'].values for p in products]
    bp = axes[0, 0].boxplot(data_list, labels=products, patch_artist=True)
    colors = ['#3498db', '#e74c3c', '#2ecc71']
    for patch, color in zip(bp['boxes'], colors):
        patch.set_facecolor(color)
    axes[0, 0].set_title('Miles Distribution by Product (Box Plot)', fontweight='bold')
    axes[0, 0].set_xlabel('Product')
    axes[0, 0].set_ylabel('Miles')

    # Histogram
    for i, product in enumerate(products):
        axes[0, 1].hist(df[df['Product'] == product]['Miles'], alpha=0.6, 
                       label=product, bins=20, color=colors[i])
    axes[0, 1].set_title('Miles Distribution by Product (Histogram)', fontweight='bold')
    axes[0, 1].set_xlabel('Miles')
    axes[0, 1].set_ylabel('Frequency')
    axes[0, 1].legend()

    # Bar plot of means
    means = df.groupby('Product')['Miles'].mean()
    stds = df.groupby('Product')['Miles'].std()
    axes[1, 0].bar(products, means, yerr=stds, color=colors, alpha=0.7, capsize=5)
    axes[1, 0].set_title('Average Miles by Product (with Std Dev)', fontweight='bold')
    axes[1, 0].set_xlabel('Product')
    axes[1, 0].set_ylabel('Average Miles')

    # Density plot
    if SEABORN_AVAILABLE:
        for i, product in enumerate(products):
            sns.kdeplot(df[df['Product'] == product]['Miles'], ax=axes[1, 1], 
                       label=product, color=colors[i])
    else:
        for i, product in enumerate(products):
            product_miles = df[df['Product'] == product]['Miles']
            axes[1, 1].hist(product_miles, bins=30, alpha=0.5, label=product, 
                           density=True, color=colors[i])
    axes[1, 1].set_title('Miles Distribution by Product (Density Plot)', fontweight='bold')
    axes[1, 1].set_xlabel('Miles')
    axes[1, 1].set_ylabel('Density')
    axes[1, 1].legend()

    plt.tight_layout()
    plt.savefig('miles_by_product.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n✓ Miles distribution by product plots saved as 'miles_by_product.png'")
except Exception as e:
    print(f"\nWarning: Could not create miles distribution plots: {e}")

# Statistical test (ANOVA)
try:
    tm195_miles = df[df['Product'] == 'TM195']['Miles']
    tm498_miles = df[df['Product'] == 'TM498']['Miles']
    tm798_miles = df[df['Product'] == 'TM798']['Miles']
    f_stat, p_value = f_oneway(tm195_miles, tm498_miles, tm798_miles)
    print(f"\nANOVA test for Miles by Product:")
    print(f"  F-statistic: {f_stat:.4f}")
    print(f"  p-value: {p_value:.4e}")
    if p_value < 0.05:
        print("  Result: There are significant differences in miles across products (p < 0.05)")
    else:
        print("  Result: No significant differences in miles across products (p >= 0.05)")
except Exception as e:
    print(f"\nWarning: Could not perform ANOVA test: {e}")

# =============================================================================
# CUSTOMER PROFILES FOR EACH PRODUCT LINE
# =============================================================================
print("\n" + "="*80)
print("CUSTOMER PROFILES FOR EACH PRODUCT LINE")
print("="*80)

products = ['TM195', 'TM498', 'TM798']
profiles = {}

for product in products:
    product_df = df[df['Product'] == product]
    profiles[product] = {
        'Count': len(product_df),
        'Percentage': (len(product_df) / len(df)) * 100
    }
    
    print(f"\n{'='*80}")
    print(f"PRODUCT: {product}")
    print(f"{'='*80}")
    print(f"Total Customers: {len(product_df)} ({profiles[product]['Percentage']:.1f}% of total)")
    
    # Gender distribution
    print(f"\nGender Distribution:")
    gender_dist = product_df['Gender'].value_counts()
    for gender, count in gender_dist.items():
        pct = (count / len(product_df)) * 100
        print(f"  {gender}: {count} ({pct:.1f}%)")
    
    # Marital Status distribution
    print(f"\nMarital Status Distribution:")
    marital_dist = product_df['MaritalStatus'].value_counts()
    for status, count in marital_dist.items():
        pct = (count / len(product_df)) * 100
        print(f"  {status}: {count} ({pct:.1f}%)")
    
    # Numerical variables
    print(f"\nNumerical Characteristics (Mean ± Std Dev):")
    for col in ['Age', 'Education', 'Usage', 'Fitness', 'Income', 'Miles']:
        mean_val = product_df[col].mean()
        std_val = product_df[col].std()
        median_val = product_df[col].median()
        print(f"  {col}:")
        print(f"    Mean: {mean_val:.2f}")
        print(f"    Median: {median_val:.2f}")
        print(f"    Std Dev: {std_val:.2f}")
        print(f"    Range: [{product_df[col].min():.2f}, {product_df[col].max():.2f}]")

# Create comparison visualization
try:
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    fig.suptitle('Customer Profile Comparison Across Products', fontsize=16, fontweight='bold')

    # Age comparison
    age_data = [df[df['Product'] == p]['Age'] for p in products]
    bp = axes[0, 0].boxplot(age_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#3498db')
    axes[0, 0].set_title('Age Distribution')
    axes[0, 0].set_ylabel('Age (years)')

    # Income comparison
    income_data = [df[df['Product'] == p]['Income'] for p in products]
    bp = axes[0, 1].boxplot(income_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#e74c3c')
    axes[0, 1].set_title('Income Distribution')
    axes[0, 1].set_ylabel('Income ($)')

    # Miles comparison
    miles_data = [df[df['Product'] == p]['Miles'] for p in products]
    bp = axes[0, 2].boxplot(miles_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#2ecc71')
    axes[0, 2].set_title('Miles Distribution')
    axes[0, 2].set_ylabel('Miles')

    # Education comparison
    edu_data = [df[df['Product'] == p]['Education'] for p in products]
    bp = axes[1, 0].boxplot(edu_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#9b59b6')
    axes[1, 0].set_title('Education Distribution')
    axes[1, 0].set_ylabel('Education (years)')

    # Usage comparison
    usage_data = [df[df['Product'] == p]['Usage'] for p in products]
    bp = axes[1, 1].boxplot(usage_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#f39c12')
    axes[1, 1].set_title('Usage Distribution')
    axes[1, 1].set_ylabel('Usage (times/week)')

    # Fitness comparison
    fitness_data = [df[df['Product'] == p]['Fitness'] for p in products]
    bp = axes[1, 2].boxplot(fitness_data, labels=products, patch_artist=True)
    for patch in bp['boxes']:
        patch.set_facecolor('#1abc9c')
    axes[1, 2].set_title('Fitness Distribution')
    axes[1, 2].set_ylabel('Fitness Level (1-5)')

    plt.tight_layout()
    plt.savefig('product_profiles_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("\n✓ Product profiles comparison saved as 'product_profiles_comparison.png'")
except Exception as e:
    print(f"\nWarning: Could not create product profiles comparison: {e}")

# Create summary table
summary_stats = df.groupby('Product').agg({
    'Age': ['mean', 'std'],
    'Education': ['mean', 'std'],
    'Usage': ['mean', 'std'],
    'Fitness': ['mean', 'std'],
    'Income': ['mean', 'std'],
    'Miles': ['mean', 'std']
}).round(2)

print("\n" + "="*80)
print("SUMMARY STATISTICS BY PRODUCT")
print("="*80)
print(summary_stats)

# Export summary to CSV
summary_stats.to_csv('product_summary_statistics.csv')
print("\n✓ Summary statistics exported to 'product_summary_statistics.csv'")

print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print("\nGenerated files:")
print("  1. variable_distributions.png")
print("  2. product_by_gender.png")
print("  3. product_by_marital_status.png")
print("  4. correlation_matrix.png")
print("  5. miles_by_product.png")
print("  6. product_profiles_comparison.png")
print("  7. product_summary_statistics.csv")
