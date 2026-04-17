import pandas as pd
import numpy as np
from datetime import datetime

class ExpenseDataCleaner:
    """Clean and preprocess expense data"""
    
    def __init__(self):
        pass
    
    def load_data(self, filepath):
        """Load raw expense data"""
        try:
            df = pd.read_csv(filepath)
            print(f"Loaded {len(df)} records from {filepath}")
            return df
        except FileNotFoundError:
            print(f"Error: File {filepath} not found")
            return None
    
    def clean_data(self, df):
        """Perform comprehensive data cleaning"""
        
        # Make a copy to avoid modifying original data
        cleaned_df = df.copy()
        
        print("Starting data cleaning...")
        print(f"Original shape: {cleaned_df.shape}")
        
        # 1. Remove duplicates
        before_dedup = len(cleaned_df)
        cleaned_df = cleaned_df.drop_duplicates()
        after_dedup = len(cleaned_df)
        print(f"Removed {before_dedup - after_dedup} duplicate records")
        
        # 2. Handle missing values
        print("\nMissing values before cleaning:")
        print(cleaned_df.isnull().sum())
        
        # Drop rows with missing critical fields
        critical_fields = ['Date', 'Amount', 'Category', 'Type']
        before_missing = len(cleaned_df)
        cleaned_df = cleaned_df.dropna(subset=critical_fields)
        after_missing = len(cleaned_df)
        print(f"Removed {before_missing - after_missing} records with missing critical fields")
        
        # Fill missing descriptions with category
        cleaned_df['Description'] = cleaned_df['Description'].fillna(cleaned_df['Category'])
        
        # Fill missing payment methods
        cleaned_df['Payment_Method'] = cleaned_df['Payment_Method'].fillna('Unknown')
        
        # 3. Convert data types
        print("\nConverting data types...")
        
        # Convert Date column
        cleaned_df['Date'] = pd.to_datetime(cleaned_df['Date'], errors='coerce')
        invalid_dates = cleaned_df['Date'].isnull().sum()
        if invalid_dates > 0:
            print(f"Removed {invalid_dates} records with invalid dates")
            cleaned_df = cleaned_df.dropna(subset=['Date'])
        
        # Convert Amount to numeric
        cleaned_df['Amount'] = pd.to_numeric(cleaned_df['Amount'], errors='coerce')
        invalid_amounts = cleaned_df['Amount'].isnull().sum()
        if invalid_amounts > 0:
            print(f"Removed {invalid_amounts} records with invalid amounts")
            cleaned_df = cleaned_df.dropna(subset=['Amount'])
        
        # 4. Standardize categorical text
        print("\nStandardizing categorical data...")
        
        # Clean category names
        cleaned_df['Category'] = cleaned_df['Category'].astype(str).str.strip().str.title()
        
        # Clean transaction types
        cleaned_df['Type'] = cleaned_df['Type'].astype(str).str.strip().str.title()
        
        # Clean payment methods
        cleaned_df['Payment_Method'] = cleaned_df['Payment_Method'].astype(str).str.strip().str.title()
        
        # Clean descriptions
        cleaned_df['Description'] = cleaned_df['Description'].astype(str).str.strip().str.title()
        
        # 5. Validate data consistency
        print("\nValidating data consistency...")
        
        # Ensure income records have positive amounts
        income_mask = cleaned_df['Type'] == 'Income'
        cleaned_df.loc[income_mask, 'Amount'] = cleaned_df.loc[income_mask, 'Amount'].abs()
        
        # Ensure expense records have positive amounts
        expense_mask = cleaned_df['Type'] == 'Expense'
        cleaned_df.loc[expense_mask, 'Amount'] = cleaned_df.loc[expense_mask, 'Amount'].abs()
        
        # 6. Create derived features
        print("\nCreating derived features...")
        
        cleaned_df['Month'] = cleaned_df['Date'].dt.month_name()
        cleaned_df['Month_Num'] = cleaned_df['Date'].dt.month
        cleaned_df['Year'] = cleaned_df['Date'].dt.year
        cleaned_df['Day'] = cleaned_df['Date'].dt.day
        cleaned_df['Weekday'] = cleaned_df['Date'].dt.day_name()
        cleaned_df['Quarter'] = cleaned_df['Date'].dt.quarter
        
        # Create year-month for sorting
        cleaned_df['Year_Month'] = cleaned_df['Date'].dt.to_period('M')
        
        print(f"\nCleaning completed!")
        print(f"Final shape: {cleaned_df.shape}")
        print(f"Date range: {cleaned_df['Date'].min()} to {cleaned_df['Date'].max()}")
        
        return cleaned_df
    
    def get_data_summary(self, df):
        """Generate comprehensive data summary"""
        
        summary = {
            'total_records': len(df),
            'date_range': {
                'start': df['Date'].min().strftime('%Y-%m-%d'),
                'end': df['Date'].max().strftime('%Y-%m-%d')
            },
            'categories': df['Category'].nunique(),
            'payment_methods': df['Payment_Method'].nunique(),
            'total_expense': df[df['Type'] == 'Expense']['Amount'].sum(),
            'total_income': df[df['Type'] == 'Income']['Amount'].sum(),
            'net_savings': df[df['Type'] == 'Income']['Amount'].sum() - df[df['Type'] == 'Expense']['Amount'].sum(),
            'avg_expense_per_transaction': df[df['Type'] == 'Expense']['Amount'].mean(),
            'avg_income_per_transaction': df[df['Type'] == 'Income']['Amount'].mean()
        }
        
        return summary
    
    def save_cleaned_data(self, df, filename='cleaned_expenses.csv'):
        """Save cleaned data to CSV"""
        df.to_csv(f'data/{filename}', index=False)
        print(f"Cleaned data saved to data/{filename}")

if __name__ == "__main__":
    cleaner = ExpenseDataCleaner()
    
    # Load raw data
    df = cleaner.load_data('data/raw_expenses.csv')
    
    if df is not None:
        # Clean data
        cleaned_df = cleaner.clean_data(df)
        
        # Get summary
        summary = cleaner.get_data_summary(cleaned_df)
        print("\nData Summary:")
        for key, value in summary.items():
            print(f"{key}: {value}")
        
        # Save cleaned data
        cleaner.save_cleaned_data(cleaned_df)
