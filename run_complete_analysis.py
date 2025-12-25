#!/usr/bin/env python3
"""
Master script to run complete CardioGood Fitness analysis
Run this script to perform the full analysis and generate all outputs
"""
import subprocess
import sys
import os

print("="*80)
print("CARDIOGOOD FITNESS - COMPLETE ANALYSIS")
print("="*80)
print("\nStep 1: Running data analysis...")
print("-"*80)

# Run analysis script
result1 = subprocess.run([sys.executable, 'analysis_only.py'], 
                        capture_output=True, text=True)
print(result1.stdout)
if result1.stderr:
    print("Warnings/Errors:", result1.stderr, file=sys.stderr)

print("\n" + "="*80)
print("Step 2: Generating visualizations...")
print("-"*80)

# Run plotting script
result2 = subprocess.run([sys.executable, 'create_plots.py'], 
                        capture_output=True, text=True)
print(result2.stdout)
if result2.stderr:
    # Filter out deprecation warnings
    errors = [line for line in result2.stderr.split('\n') 
              if 'MatplotlibDeprecationWarning' not in line]
    if errors:
        print("Warnings/Errors:", '\n'.join(errors), file=sys.stderr)

print("\n" + "="*80)
print("ANALYSIS COMPLETE!")
print("="*80)
print("\nGenerated Files:")
print("  1. analysis_results.txt - Detailed analysis output")
print("  2. product_summary_statistics.csv - Summary statistics by product")
print("  3. variable_distributions.png - Variable distribution plots")
print("  4. product_by_gender.png - Product distribution by gender")
print("  5. product_by_marital_status.png - Product distribution by marital status")
print("  6. correlation_matrix.png - Correlation heatmap")
print("  7. miles_by_product.png - Miles distribution by product")
print("  8. product_profiles_comparison.png - Comparative profiles")
print("  9. ANALYSIS_REPORT.md - Comprehensive analysis report")
print("\n" + "="*80)

