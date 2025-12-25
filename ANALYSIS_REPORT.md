# CardioGood Fitness Customer Data Analysis Report

## Executive Summary

This report presents a comprehensive analysis of customer data for CardioGood Fitness treadmill products. The analysis was conducted to identify the profile of typical customers for each treadmill product line (TM195, TM498, and TM798) and to understand differences across product lines with respect to customer characteristics.

**Dataset Overview:**
- Total Records: 180 customers
- Time Period: Past 3 months
- Products Analyzed: TM195, TM498, TM798

---

## 1. Variable Types in the Dataset

### Categorical (Nominal) Variables:
- **Product**: TM195, TM498, TM798
- **Gender**: Male, Female
- **MaritalStatus**: Single, Partnered

### Numerical (Discrete) Variables:
- **Age**: Customer age in years
- **Education**: Education level in years
- **Usage**: Average number of times the customer plans to use the treadmill per week
- **Fitness**: Self-rated fitness level on a 1-5 scale (1 = poor shape, 5 = excellent shape)

### Numerical (Continuous) Variables:
- **Income**: Annual household income in dollars
- **Miles**: Average number of miles the customer expects to walk/run per week

---

## 2. Distribution of Variables

### Product Distribution:
- **TM195**: 80 customers (44.4%) - Most popular
- **TM498**: 60 customers (33.3%)
- **TM798**: 40 customers (22.2%) - Least popular

### Gender Distribution:
- **Male**: 104 customers (57.8%)
- **Female**: 76 customers (42.2%)

### Marital Status Distribution:
- **Partnered**: 107 customers (59.4%)
- **Single**: 73 customers (40.6%)

### Key Numerical Variable Statistics:

| Variable | Mean | Median | Std Dev | Min | Max |
|----------|------|--------|---------|-----|-----|
| Age | 28.79 | 26.00 | 6.94 | 18 | 50 |
| Education | 15.57 | 16.00 | 1.62 | 12 | 21 |
| Usage | 3.46 | 3.00 | 1.56 | 2 | 7 |
| Fitness | 3.31 | 3.00 | 0.96 | 1 | 5 |
| Income | $53,720 | $50,597 | $16,507 | $29,562 | $104,581 |
| Miles | 103.19 | 94.00 | 51.86 | 21 | 360 |

---

## 3. Product Popularity by Gender

### Analysis Results:

**Male Customers:**
- TM195: 38.5% of male customers
- TM498: 29.8% of male customers
- TM798: 31.7% of male customers

**Female Customers:**
- TM195: 52.6% of female customers
- TM498: 38.2% of female customers
- TM798: 9.2% of female customers

### Key Insights:
- **TM195 is more popular among females** (52.6% vs 38.5%)
- **TM798 is strongly preferred by males** (31.7% vs 9.2% for females)
- **TM498 shows more balanced gender distribution** (29.8% males vs 38.2% females)
- Within TM798 customers, 82.5% are male, making it the most male-dominated product

---

## 4. Product Purchase and Marital Status

### Analysis Results:

**Single Customers:**
- TM195: 47.9%
- TM498: 35.6%
- TM798: 16.4%

**Partnered Customers:**
- TM195: 41.1%
- TM498: 31.8%
- TM798: 27.1%

### Statistical Test (Chi-square):
- Chi-square statistic: 4.13
- p-value: 0.127
- **Result**: No significant association between marital status and product purchase (p >= 0.05)

### Key Insights:
- Single customers show slightly higher preference for TM195
- Partnered customers show slightly higher preference for TM798
- However, the differences are not statistically significant

---

## 5. Correlation Analysis

### Strong Correlations (|r| > 0.5):

1. **Usage - Miles**: r = 0.78 (Strong positive correlation)
   - Customers who plan to use the treadmill more frequently also expect to walk/run more miles

2. **Fitness - Miles**: r = 0.79 (Strong positive correlation)
   - Higher fitness level is associated with higher expected miles per week

3. **Usage - Fitness**: r = 0.52 (Moderate positive correlation)
   - More frequent usage is associated with higher fitness levels

4. **Income - Education**: r = 0.63 (Strong positive correlation)
   - Higher education is associated with higher income

### Correlation Insights:
- **Usage, Fitness, and Miles** form a cluster of related variables
- **Income and Education** show expected positive relationship
- Age shows weak correlations with other variables

---

## 6. Miles Distribution by Product

### Summary Statistics:

| Product | Mean Miles | Median | Std Dev | Min | Max |
|---------|------------|--------|---------|-----|-----|
| TM195 | 82.79 | 85.00 | 28.87 | 21 | 141 |
| TM498 | 87.93 | 85.00 | 33.26 | 33 | 170 |
| TM798 | 166.90 | 160.00 | 60.07 | 80 | 360 |

### Statistical Test (ANOVA):
- F-statistic: 85.58
- p-value: < 0.001
- **Result**: There are **highly significant differences** in miles across products (p < 0.05)

### Key Insights:
- **TM798 customers expect to run/walk significantly more miles** (average 166.9 miles/week) compared to TM195 (82.8 miles/week) and TM498 (87.9 miles/week)
- TM798 shows the highest variability in expected miles
- TM195 and TM498 show similar average miles, but TM498 has slightly higher variance

---

## 7. Customer Profiles by Product Line

### TM195 Profile (80 customers - 44.4% of total)

**Demographics:**
- **Gender**: 57.5% Male, 42.5% Female
- **Marital Status**: 51.3% Partnered, 48.8% Single
- **Age**: Mean 28.55 years (Std: 7.22), Range: 18-50

**Characteristics:**
- **Education**: Mean 15.04 years (Std: 1.22), Range: 12-18
- **Income**: Mean $46,418 (Std: $9,076), Range: $29,562-$67,230
- **Usage**: Mean 3.00 times/week (Std: 1.10), Range: 2-5
- **Fitness**: Mean 3.00 (Std: 0.82), Range: 1-5
- **Miles**: Mean 82.79 miles/week (Std: 28.87), Range: 21-141

**Profile Summary**: Entry-level customers, younger, lower income, moderate usage, basic fitness goals.

---

### TM498 Profile (60 customers - 33.3% of total)

**Demographics:**
- **Gender**: 55.0% Male, 45.0% Female
- **Marital Status**: 58.3% Partnered, 41.7% Single
- **Age**: Mean 28.90 years (Std: 6.65), Range: 19-48

**Characteristics:**
- **Education**: Mean 15.12 years (Std: 1.22), Range: 12-18
- **Income**: Mean $48,974 (Std: $8,654), Range: $35,247-$66,342
- **Usage**: Mean 3.50 times/week (Std: 1.54), Range: 2-7
- **Fitness**: Mean 3.32 (Std: 0.93), Range: 1-5
- **Miles**: Mean 87.93 miles/week (Std: 33.26), Range: 33-170

**Profile Summary**: Mid-level customers, similar age to TM195, slightly higher income and usage, moderate fitness goals.

---

### TM798 Profile (40 customers - 22.2% of total)

**Demographics:**
- **Gender**: 82.5% Male, 17.5% Female
- **Marital Status**: 70.0% Partnered, 30.0% Single
- **Age**: Mean 29.10 years (Std: 6.97), Range: 22-48

**Characteristics:**
- **Education**: Mean 17.32 years (Std: 1.64), Range: 14-21
- **Income**: Mean $75,442 (Std: $18,506), Range: $48,556-$104,581
- **Usage**: Mean 4.78 times/week (Std: 0.95), Range: 3-7
- **Fitness**: Mean 4.62 (Std: 0.67), Range: 3-5
- **Miles**: Mean 166.90 miles/week (Std: 60.07), Range: 80-360

**Profile Summary**: Premium customers, higher education and income, frequent usage, high fitness level, intensive training goals.

---

## Key Findings and Recommendations

### 1. Product Segmentation is Clear
- Three distinct customer segments exist, with TM798 serving a clearly differentiated premium market
- TM195 and TM498 serve similar but slightly different entry/mid-level markets

### 2. Gender Preferences
- **Targeting Strategy**: 
  - TM195: Market more to females (52.6% of female customers choose this)
  - TM498: Slightly more female-oriented (38.2% of females vs 29.8% of males)
  - TM798: Strongly male-oriented (31.7% of males vs only 9.2% of females; 82.5% of TM798 customers are male)
- Consider product features or marketing messages that appeal to gender-specific preferences, especially for TM798 which shows strong male preference

### 3. Income and Education Drive Premium Product Choice
- TM798 customers have significantly higher income ($75K vs $46-49K) and education (17.3 vs 15.0-15.1 years)
- Premium pricing strategy aligns with customer capacity to pay

### 4. Usage Intensity Varies by Product
- TM798 customers are serious fitness enthusiasts (4.78 uses/week, 166.9 miles/week)
- Emphasize durability, advanced features, and performance for TM798
- Focus on ease of use and value for TM195 and TM498

### 5. Marital Status Not a Strong Differentiator
- No significant relationship found between marital status and product choice
- Marketing can be consistent across marital status segments

---

## Files Generated

1. **analysis_only.py** - Python script for data analysis
2. **create_plots.py** - Python script for generating visualizations
3. **analysis_results.txt** - Detailed text output of all analyses
4. **product_summary_statistics.csv** - Summary statistics by product
5. **variable_distributions.png** - Distribution plots for all variables
6. **product_by_gender.png** - Product distribution by gender
7. **product_by_marital_status.png** - Product distribution by marital status
8. **correlation_matrix.png** - Correlation heatmap
9. **miles_by_product.png** - Miles distribution by product
10. **product_profiles_comparison.png** - Comparative profiles across products

---

## Conclusion

The analysis successfully identified distinct customer profiles for each CardioGood Fitness treadmill product line. The TM798 serves a premium market segment with higher income, education, and fitness goals, while TM195 and TM498 serve entry and mid-level markets. Gender shows significant differences in product preferences, with males preferring TM195 and females showing more balanced preferences. The findings support differentiated marketing strategies for each product line.

