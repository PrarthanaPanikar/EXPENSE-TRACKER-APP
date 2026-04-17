#!/usr/bin/env python3
"""
Expense Tracker App - Main Execution Script
Data Science Project for Financial Analysis and Visualization
"""

import os
import sys
from pathlib import Path

# Add src directory to path
sys.path.append(str(Path(__file__).parent / "src"))

from data_generator import ExpenseDataGenerator
from data_cleaner import ExpenseDataCleaner
from analyzer import ExpenseAnalyzer
from visualizer import ExpenseVisualizer

def main():
    """Main function to run the complete Expense Tracker pipeline"""
    
    print("Starting Expense Tracker App...")
    print("=" * 50)
    
    # Step 1: Generate synthetic data
    print("\nStep 1: Generating synthetic expense data...")
    generator = ExpenseDataGenerator()
    df = generator.generate_expenses(num_records=1000)
    generator.save_data(df)
    
    # Step 2: Clean the data
    print("\nStep 2: Cleaning and preprocessing data...")
    cleaner = ExpenseDataCleaner()
    cleaned_df = cleaner.clean_data(df)
    cleaner.save_cleaned_data(cleaned_df)
    
    # Display data summary
    summary = cleaner.get_data_summary(cleaned_df)
    print("\nData Summary:")
    for key, value in summary.items():
        if isinstance(value, dict):
            print(f"  {key}:")
            for sub_key, sub_value in value.items():
                print(f"    {sub_key}: {sub_value}")
        else:
            print(f"  {key}: {value}")
    
    # Step 3: Perform analysis
    print("\nStep 3: Performing expense analysis...")
    analyzer = ExpenseAnalyzer()
    analyzer.df = cleaned_df  # Set the data directly
    
    # Generate insights
    insights = analyzer.generate_insights(cleaned_df)
    print("\nKey Insights:")
    for insight in insights:
        print(f"  * {insight['message']}")
    
    # Step 4: Create visualizations
    print("\nStep 4: Creating visualizations...")
    visualizer = ExpenseVisualizer()
    visualizer.create_all_visualizations(cleaned_df)
    
    # Step 5: Save insights to file
    print("\nStep 5: Saving insights report...")
    os.makedirs('outputs', exist_ok=True)
    
    with open('outputs/insights.txt', 'w') as f:
        f.write("EXPENSE TRACKER ANALYSIS REPORT\n")
        f.write("=" * 40 + "\n\n")
        
        # Overview
        f.write("OVERVIEW:\n")
        for key, value in summary.items():
            if isinstance(value, dict):
                f.write(f"{key}:\n")
                for sub_key, sub_value in value.items():
                    f.write(f"  {sub_key}: {sub_value}\n")
            else:
                f.write(f"{key}: {value}\n")
        
        f.write("\nKEY INSIGHTS:\n")
        for insight in insights:
            f.write(f"* {insight['message']}\n")
            f.write(f"  Recommendation: {insight['recommendation']}\n\n")
    
    print("\nExpense Tracker App completed successfully!")
    print("\nGenerated Files:")
    print("  * data/raw_expenses.csv - Raw synthetic data")
    print("  * data/cleaned_expenses.csv - Cleaned data")
    print("  * outputs/charts/ - All visualization charts")
    print("  * outputs/insights.txt - Analysis insights")
    print("  * outputs/charts/interactive_dashboard.html - Interactive dashboard")
    
    print("\nTo run the Streamlit dashboard:")
    print("  streamlit run src/app.py")
    
    print("\nTo view the interactive dashboard:")
    print("  Open outputs/charts/interactive_dashboard.html in your browser")

if __name__ == "__main__":
    main()
