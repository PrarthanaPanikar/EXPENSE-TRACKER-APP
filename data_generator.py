import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

class ExpenseDataGenerator:
    """Generate realistic synthetic expense data for testing and demonstration"""
    
    def __init__(self):
        self.categories = {
            'Food': ['Restaurant', 'Groceries', 'Coffee', 'Fast Food', 'Delivery'],
            'Transport': ['Uber', 'Bus', 'Metro', 'Petrol', 'Auto', 'Train'],
            'Bills': ['Electricity', 'Water', 'Internet', 'Phone', 'Rent', 'Gas'],
            'Entertainment': ['Movies', 'Games', 'Concert', 'Subscription', 'Books'],
            'Shopping': ['Clothes', 'Electronics', 'Home', 'Personal Care'],
            'Health': ['Medicine', 'Doctor', 'Gym', 'Insurance'],
            'Education': ['Course', 'Books', 'Stationery', 'Online Learning'],
            'Income': ['Salary', 'Freelance', 'Investment', 'Gift', 'Refund']
        }
        
        self.payment_methods = ['Cash', 'Card', 'UPI', 'Bank Transfer', 'Wallet']
        
    def generate_expenses(self, num_records=1000, start_date='2023-01-01', end_date='2024-04-17'):
        """Generate synthetic expense data"""
        
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
        
        data = []
        
        for i in range(num_records):
            # Generate random date
            random_days = random.randint(0, (end - start).days)
            date = start + timedelta(days=random_days)
            
            # Select category and description
            category = random.choice(list(self.categories.keys()))
            description = random.choice(self.categories[category])
            
            # Generate amount based on category
            if category == 'Income':
                amount = round(random.uniform(5000, 50000), 2)
                transaction_type = 'Income'
            else:
                # Expense amounts by category
                if category == 'Food':
                    amount = round(random.uniform(50, 2000), 2)
                elif category == 'Transport':
                    amount = round(random.uniform(20, 1500), 2)
                elif category == 'Bills':
                    amount = round(random.uniform(500, 10000), 2)
                elif category == 'Entertainment':
                    amount = round(random.uniform(100, 3000), 2)
                elif category == 'Shopping':
                    amount = round(random.uniform(200, 8000), 2)
                elif category == 'Health':
                    amount = round(random.uniform(100, 5000), 2)
                elif category == 'Education':
                    amount = round(random.uniform(500, 15000), 2)
                else:
                    amount = round(random.uniform(50, 5000), 2)
                
                transaction_type = 'Expense'
            
            payment_method = random.choice(self.payment_methods)
            
            data.append({
                'Date': date.strftime('%Y-%m-%d'),
                'Category': category,
                'Description': description,
                'Amount': amount,
                'Type': transaction_type,
                'Payment_Method': payment_method
            })
        
        df = pd.DataFrame(data)
        df = df.sort_values('Date').reset_index(drop=True)
        return df
    
    def save_data(self, df, filename='raw_expenses.csv'):
        """Save generated data to CSV file"""
        df.to_csv(f'data/{filename}', index=False)
        print(f"Data saved to data/{filename}")
        print(f"Generated {len(df)} records")
        print(f"Date range: {df['Date'].min()} to {df['Date'].max()}")

if __name__ == "__main__":
    generator = ExpenseDataGenerator()
    df = generator.generate_expenses(num_records=1000)
    generator.save_data(df)
    
    # Display sample data
    print("\nSample Data:")
    print(df.head())
    print(f"\nData Summary:")
    print(f"Total Records: {len(df)}")
    print(f"Categories: {df['Category'].nunique()}")
    print(f"Total Expense: {df[df['Type'] == 'Expense']['Amount'].sum():,.2f}")
    print(f"Total Income: {df[df['Type'] == 'Income']['Amount'].sum():,.2f}")
