# CardioGood Fitness Customer Data Analysis

This repository contains a comprehensive analysis of customer data for CardioGood Fitness treadmill products, conducted to identify customer profiles for each product line.

## Files Overview

### Data
- `CardioGoodFitness.csv` - The original dataset with 180 customer records

### Analysis Scripts
- `analysis_only.py` - Performs all statistical analysis and generates text output
- `create_plots.py` - Generates all visualization plots
- `run_complete_analysis.py` - Master script to run the complete analysis
- `cardio_analysis.py` - Original comprehensive script (may have compatibility issues on some systems)

### Output Files
- `analysis_results.txt` - Detailed text output with all analysis results
- `product_summary_statistics.csv` - Summary statistics by product in CSV format
- `ANALYSIS_REPORT.md` - Comprehensive markdown report with findings and insights

### Visualizations
- `variable_distributions.png` - Distribution plots for all variables
- `product_by_gender.png` - Product distribution by gender
- `product_by_marital_status.png` - Product distribution by marital status
- `correlation_matrix.png` - Correlation heatmap of numerical variables
- `miles_by_product.png` - Miles distribution by product
- `product_profiles_comparison.png` - Comparative customer profiles across products

## Quick Start

### Running the Complete Analysis

```bash
python3 run_complete_analysis.py
```

Or run individually:

```bash
# Step 1: Run analysis
python3 analysis_only.py

# Step 2: Create visualizations
python3 create_plots.py
```

## Analysis Questions Addressed

1. **What are the different types of variables in the data?**
   - Categorical (Product, Gender, MaritalStatus)
   - Numerical discrete (Age, Education, Usage, Fitness)
   - Numerical continuous (Income, Miles)

2. **What is the distribution of different variables in the data?**
   - Complete distributions analyzed for all variables
   - See `analysis_results.txt` or `ANALYSIS_REPORT.md` for details

3. **Which product is more popular among males or females?**
   - TM195: More popular with females (52.6% of female customers)
   - TM798: Strongly preferred by males (82.5% of TM798 customers are male)
   - TM498: Relatively balanced gender distribution

4. **Is the product purchase affected by the marital status of the customer?**
   - Chi-square test shows no significant association (p = 0.96)
   - Marital status does not significantly affect product choice

5. **Is there a significant correlation among some of the variables?**
   - Strong correlations found:
     - Usage - Miles (r = 0.76)
     - Fitness - Miles (r = 0.79)
     - Education - Income (r = 0.63)
   - See correlation matrix for full details

6. **What is the distribution of the average number of miles for each product?**
   - TM195: 82.8 miles/week (avg)
   - TM498: 87.9 miles/week (avg)
   - TM798: 166.9 miles/week (avg) - significantly higher
   - ANOVA test confirms significant differences (p < 0.001)

## Customer Profiles Summary

### TM195 (Entry-Level)
- 44.4% of customers
- Average income: $46,418
- Average age: 28.6 years
- Most popular with females
- Moderate usage (3.1 times/week, 82.8 miles/week)

### TM498 (Mid-Level)
- 33.3% of customers
- Average income: $48,974
- Average age: 28.9 years
- Balanced gender distribution
- Moderate usage (3.1 times/week, 87.9 miles/week)

### TM798 (Premium)
- 22.2% of customers
- Average income: $75,442
- Average age: 29.1 years
- Higher education (17.3 years)
- Strongly male-oriented (82.5% male)
- High usage (4.8 times/week, 166.9 miles/week)
- High fitness level (4.6/5)

## Requirements

- Python 3.6+
- pandas
- numpy
- matplotlib
- scipy

Install dependencies:
```bash
pip install pandas numpy matplotlib scipy
```

## Key Insights

1. **Clear product segmentation** exists with TM798 serving a premium market
2. **Gender preferences** vary significantly by product
3. **Income and education** strongly correlate with premium product choice
4. **Usage intensity** is a key differentiator (TM798 customers are serious fitness enthusiasts)
5. **Marital status** is not a significant factor in product choice

For detailed findings, see `ANALYSIS_REPORT.md`.

