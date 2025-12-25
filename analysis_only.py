"""
Analysis portion - generates all statistics and text output
"""
import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency, f_oneway
import warnings
warnings.filterwarnings('ignore')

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

# Statistical test (Chi-square test)
chi2, p_value, dof, expected = chi2_contingency(pd.crosstab(df['MaritalStatus'], df['Product']))
print(f"\nChi-square test for Marital Status and Product:")
print(f"  Chi-square statistic: {chi2:.4f}")
print(f"  p-value: {p_value:.4f}")
print(f"  Degrees of freedom: {dof}")
if p_value < 0.05:
    print("  Result: There is a significant association (p < 0.05)")
else:
    print("  Result: No significant association (p >= 0.05)")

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

# Statistical test (ANOVA)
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

# Export summary to CSV (optional - uncomment if needed)
# import os
# os.makedirs('outputs', exist_ok=True)
# summary_stats.to_csv('outputs/product_summary_statistics.csv')
# print("\n✓ Summary statistics exported to 'outputs/product_summary_statistics.csv'")

print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)

