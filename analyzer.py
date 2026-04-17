import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class ExpenseAnalyzer:
    """Analyze expense data and generate insights"""
    
    def __init__(self):
        pass
    
    def load_data(self, filepath):
        """Load cleaned expense data"""
        try:
            df = pd.read_csv(filepath)
            df['Date'] = pd.to_datetime(df['Date'])
            print(f"Loaded {len(df)} records from {filepath}")
            return df
        except FileNotFoundError:
            print(f"Error: File {filepath} not found")
            return None
    
    def category_analysis(self, df):
        """Perform category-wise analysis"""
        
        # Separate expenses and income
        expenses = df[df['Type'] == 'Expense']
        income = df[df['Type'] == 'Income']
        
        category_stats = {}
        
        for category in df['Category'].unique():
            cat_data = expenses[expenses['Category'] == category]
            
            if len(cat_data) > 0:
                category_stats[category] = {
                    'total_amount': cat_data['Amount'].sum(),
                    'avg_amount': cat_data['Amount'].mean(),
                    'transaction_count': len(cat_data),
                    'percentage_of_total': (cat_data['Amount'].sum() / expenses['Amount'].sum()) * 100,
                    'max_transaction': cat_data['Amount'].max(),
                    'min_transaction': cat_data['Amount'].min(),
                    'most_common_payment': cat_data['Payment_Method'].mode().iloc[0] if len(cat_data) > 0 else None
                }
        
        return category_stats
    
    def monthly_analysis(self, df):
        """Perform monthly trend analysis"""
        
        # Create monthly aggregates
        monthly = df.groupby(['Year', 'Month_Num', 'Month']).agg({
            'Amount': ['sum', 'mean', 'count']
        }).reset_index()
        
        # Flatten column names
        monthly.columns = ['Year', 'Month_Num', 'Month', 'Total_Amount', 'Avg_Amount', 'Transaction_Count']
        
        # Separate expenses and income
        expenses = df[df['Type'] == 'Expense']
        income = df[df['Type'] == 'Income']
        
        monthly_expenses = expenses.groupby(['Year', 'Month_Num', 'Month'])['Amount'].sum().reset_index()
        monthly_income = income.groupby(['Year', 'Month_Num', 'Month'])['Amount'].sum().reset_index()
        
        # Merge expenses and income
        monthly_trends = pd.merge(monthly_expenses, monthly_income, 
                                 on=['Year', 'Month_Num', 'Month'], 
                                 how='outer', suffixes=('_Expense', '_Income'))
        
        # Fill NaN with 0
        monthly_trends = monthly_trends.fillna(0)
        
        # Calculate net savings
        monthly_trends['Net_Savings'] = monthly_trends['Amount_Income'] - monthly_trends['Amount_Expense']
        
        # Sort by date
        monthly_trends = monthly_trends.sort_values(['Year', 'Month_Num'])
        
        return monthly_trends
    
    def weekday_analysis(self, df):
        """Analyze spending patterns by weekday"""
        
        expenses = df[df['Type'] == 'Expense']
        
        weekday_stats = expenses.groupby('Weekday').agg({
            'Amount': ['sum', 'mean', 'count']
        }).reset_index()
        
        # Flatten column names
        weekday_stats.columns = ['Weekday', 'Total_Amount', 'Avg_Amount', 'Transaction_Count']
        
        # Order weekdays properly
        weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        weekday_stats['Weekday'] = pd.Categorical(weekday_stats['Weekday'], categories=weekday_order, ordered=True)
        weekday_stats = weekday_stats.sort_values('Weekday')
        
        return weekday_stats
    
    def payment_method_analysis(self, df):
        """Analyze payment method preferences"""
        
        expenses = df[df['Type'] == 'Expense']
        
        payment_stats = expenses.groupby('Payment_Method').agg({
            'Amount': ['sum', 'mean', 'count']
        }).reset_index()
        
        # Flatten column names
        payment_stats.columns = ['Payment_Method', 'Total_Amount', 'Avg_Amount', 'Transaction_Count']
        
        # Calculate percentages
        total_expense = expenses['Amount'].sum()
        payment_stats['Percentage'] = (payment_stats['Total_Amount'] / total_expense) * 100
        
        return payment_stats.sort_values('Total_Amount', ascending=False)
    
    def detect_anomalies(self, df):
        """Detect unusual spending patterns"""
        
        expenses = df[df['Type'] == 'Expense']
        
        anomalies = []
        
        # High spending anomalies (amounts > 3 standard deviations from mean)
        mean_amount = expenses['Amount'].mean()
        std_amount = expenses['Amount'].std()
        threshold = mean_amount + (3 * std_amount)
        
        high_spending = expenses[expenses['Amount'] > threshold]
        for _, transaction in high_spending.iterrows():
            anomalies.append({
                'type': 'High Spending',
                'date': transaction['Date'],
                'category': transaction['Category'],
                'amount': transaction['Amount'],
                'description': transaction['Description'],
                'reason': f'Amount {transaction["Amount"]:.2f} is {((transaction["Amount"] - mean_amount) / std_amount):.1f} std deviations above mean'
            })
        
        # Category anomalies (unusual spending in normally low categories)
        category_means = expenses.groupby('Category')['Amount'].mean()
        
        for _, transaction in expenses.iterrows():
            cat_mean = category_means[transaction['Category']]
            if transaction['Amount'] > cat_mean * 5:  # 5x the category average
                anomalies.append({
                    'type': 'Category Anomaly',
                    'date': transaction['Date'],
                    'category': transaction['Category'],
                    'amount': transaction['Amount'],
                    'description': transaction['Description'],
                    'reason': f'Amount is {transaction["Amount"]/cat_mean:.1f}x the category average'
                })
        
        return anomalies
    
    def generate_insights(self, df):
        """Generate actionable insights from the data"""
        
        insights = []
        
        # Get basic stats
        expenses = df[df['Type'] == 'Expense']
        income = df[df['Type'] == 'Income']
        
        total_expense = expenses['Amount'].sum()
        total_income = income['Amount'].sum()
        savings_rate = ((total_income - total_expense) / total_income * 100) if total_income > 0 else 0
        
        # Savings rate insight
        if savings_rate < 10:
            insights.append({
                'type': 'Financial Health',
                'priority': 'High',
                'message': f'Your savings rate is {savings_rate:.1f}%. Consider reducing expenses to improve financial health.',
                'recommendation': 'Aim for at least 20% savings rate for better financial security.'
            })
        elif savings_rate > 30:
            insights.append({
                'type': 'Financial Health',
                'priority': 'Positive',
                'message': f'Excellent savings rate of {savings_rate:.1f}%. You\'re on track for financial goals!',
                'recommendation': 'Consider investing surplus savings for better returns.'
            })
        
        # Top spending category
        category_stats = self.category_analysis(df)
        top_category = max(category_stats.items(), key=lambda x: x[1]['total_amount'])
        
        if top_category[1]['percentage_of_total'] > 40:
            insights.append({
                'type': 'Spending Pattern',
                'priority': 'Medium',
                'message': f'{top_category[0]} accounts for {top_category[1]["percentage_of_total"]:.1f}% of your expenses.',
                'recommendation': f'Review your {top_category[0].lower()} spending and look for optimization opportunities.'
            })
        
        # Monthly trend
        monthly_trends = self.monthly_analysis(df)
        if len(monthly_trends) >= 2:
            recent_months = monthly_trends.tail(3)
            avg_recent_expense = recent_months['Amount_Expense'].mean()
            
            if len(monthly_trends) >= 6:
                earlier_months = monthly_trends.iloc[-6:-3]
                avg_earlier_expense = earlier_months['Amount_Expense'].mean()
                
                if avg_recent_expense > avg_earlier_expense * 1.2:
                    insights.append({
                        'type': 'Trend Alert',
                        'priority': 'Medium',
                        'message': 'Your expenses have increased by 20% or more in recent months.',
                        'recommendation': 'Review recent spending and identify areas to cut back.'
                    })
        
        return insights
    
    def get_summary_report(self, df):
        """Generate comprehensive summary report"""
        
        expenses = df[df['Type'] == 'Expense']
        income = df[df['Type'] == 'Income']
        
        report = {
            'overview': {
                'total_transactions': len(df),
                'total_expense': expenses['Amount'].sum(),
                'total_income': income['Amount'].sum(),
                'net_savings': income['Amount'].sum() - expenses['Amount'].sum(),
                'savings_rate': ((income['Amount'].sum() - expenses['Amount'].sum()) / income['Amount'].sum() * 100) if income['Amount'].sum() > 0 else 0,
                'date_range': {
                    'start': df['Date'].min().strftime('%Y-%m-%d'),
                    'end': df['Date'].max().strftime('%Y-%m-%d')
                }
            },
            'category_analysis': self.category_analysis(df),
            'monthly_trends': self.monthly_analysis(df),
            'weekday_patterns': self.weekday_analysis(df),
            'payment_methods': self.payment_method_analysis(df),
            'anomalies': self.detect_anomalies(df),
            'insights': self.generate_insights(df)
        }
        
        return report

if __name__ == "__main__":
    analyzer = ExpenseAnalyzer()
    
    # Load cleaned data
    df = analyzer.load_data('data/cleaned_expenses.csv')
    
    if df is not None:
        # Generate full report
        report = analyzer.get_summary_report(df)
        
        print("=== EXPENSE ANALYSIS REPORT ===\n")
        
        print("OVERVIEW:")
        for key, value in report['overview'].items():
            if key != 'date_range':
                print(f"{key.replace('_', ' ').title()}: {value:,.2f}" if isinstance(value, (int, float)) else f"{key.replace('_', ' ').title()}: {value}")
        
        print(f"\nDate Range: {report['overview']['date_range']['start']} to {report['overview']['date_range']['end']}")
        
        print("\nTOP SPENDING CATEGORIES:")
        sorted_categories = sorted(report['category_analysis'].items(), key=lambda x: x[1]['total_amount'], reverse=True)
        for i, (category, stats) in enumerate(sorted_categories[:5]):
            print(f"{i+1}. {category}: ₹{stats['total_amount']:,.2f} ({stats['percentage_of_total']:.1f}%)")
        
        print(f"\nKEY INSIGHTS:")
        for insight in report['insights']:
            print(f"• {insight['message']}")
