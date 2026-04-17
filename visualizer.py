import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import numpy as np

class ExpenseVisualizer:
    """Create comprehensive visualizations for expense data"""
    
    def __init__(self):
        # Set style for matplotlib
        plt.style.use('seaborn-v0_8')
        sns.set_palette("husl")
        
        # Color scheme
        self.colors = {
            'primary': '#2E86AB',
            'secondary': '#A23B72',
            'accent': '#F18F01',
            'success': '#C73E1D',
            'warning': '#F4A261',
            'info': '#264653'
        }
    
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
    
    def create_category_pie_chart(self, df, save_path='outputs/charts/category_pie.png'):
        """Create pie chart for expense distribution by category"""
        
        expenses = df[df['Type'] == 'Expense']
        category_totals = expenses.groupby('Category')['Amount'].sum().sort_values(ascending=False)
        
        # Create figure
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Create pie chart
        wedges, texts, autotexts = ax.pie(category_totals.values, 
                                         labels=category_totals.index,
                                         autopct='%1.1f%%',
                                         startangle=90,
                                         colors=sns.color_palette("husl", len(category_totals)))
        
        # Enhance text
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(10)
        
        ax.set_title('Expense Distribution by Category', fontsize=16, fontweight='bold', pad=20)
        
        # Save figure
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
        
        return fig
    
    def create_monthly_trend_chart(self, df, save_path='outputs/charts/monthly_trend.png'):
        """Create line chart for monthly income vs expense trends"""
        
        # Prepare data
        monthly = df.groupby(['Year', 'Month_Num', 'Month']).agg({
            'Amount': 'sum'
        }).reset_index()
        
        # Separate expenses and income
        expenses = df[df['Type'] == 'Expense']
        income = df[df['Type'] == 'Income']
        
        monthly_expenses = expenses.groupby(['Year', 'Month_Num', 'Month'])['Amount'].sum().reset_index()
        monthly_income = income.groupby(['Year', 'Month_Num', 'Month'])['Amount'].sum().reset_index()
        
        # Merge data
        monthly_trends = pd.merge(monthly_expenses, monthly_income, 
                                 on=['Year', 'Month_Num', 'Month'], 
                                 how='outer', suffixes=('_Expense', '_Income'))
        monthly_trends = monthly_trends.fillna(0)
        
        # Create month labels
        monthly_trends['Month_Label'] = monthly_trends['Month'].str[:3] + ' ' + monthly_trends['Year'].astype(str)
        monthly_trends = monthly_trends.sort_values(['Year', 'Month_Num'])
        
        # Create figure
        fig, ax = plt.subplots(figsize=(14, 7))
        
        # Plot lines
        ax.plot(monthly_trends['Month_Label'], monthly_trends['Amount_Expense'], 
                marker='o', linewidth=3, markersize=8, label='Expenses', color=self.colors['primary'])
        ax.plot(monthly_trends['Month_Label'], monthly_trends['Amount_Income'], 
                marker='s', linewidth=3, markersize=8, label='Income', color=self.colors['success'])
        
        # Customize
        ax.set_title('Monthly Income vs Expenses Trend', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Month', fontsize=12)
        ax.set_ylabel('Amount (₹)', fontsize=12)
        ax.legend(fontsize=12)
        ax.grid(True, alpha=0.3)
        
        # Rotate x-axis labels
        plt.xticks(rotation=45, ha='right')
        
        # Format y-axis
        ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₹{x/1000:.0f}K'))
        
        # Save figure
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
        
        return fig
    
    def create_category_bar_chart(self, df, save_path='outputs/charts/category_bar.png'):
        """Create bar chart for total spending by category"""
        
        expenses = df[df['Type'] == 'Expense']
        category_totals = expenses.groupby('Category')['Amount'].sum().sort_values(ascending=True)
        
        # Create figure
        fig, ax = plt.subplots(figsize=(12, 8))
        
        # Create horizontal bar chart
        bars = ax.barh(category_totals.index, category_totals.values, 
                       color=sns.color_palette("viridis", len(category_totals)))
        
        # Customize
        ax.set_title('Total Spending by Category', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Amount (₹)', fontsize=12)
        ax.set_ylabel('Category', fontsize=12)
        
        # Add value labels on bars
        for i, (category, amount) in enumerate(category_totals.items()):
            ax.text(amount + (max(category_totals.values) * 0.01), i, f'₹{amount:,.0f}', 
                   va='center', fontweight='bold')
        
        # Format x-axis
        ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₹{x/1000:.0f}K'))
        
        # Add grid
        ax.grid(True, alpha=0.3, axis='x')
        
        # Save figure
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
        
        return fig
    
    def create_weekday_heatmap(self, df, save_path='outputs/charts/weekday_heatmap.png'):
        """Create heatmap for spending patterns by weekday and category"""
        
        expenses = df[df['Type'] == 'Expense']
        
        # Create pivot table
        weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        expenses['Weekday'] = pd.Categorical(expenses['Weekday'], categories=weekday_order, ordered=True)
        
        pivot_data = expenses.pivot_table(values='Amount', 
                                        index='Weekday', 
                                        columns='Category', 
                                        aggfunc='sum', 
                                        fill_value=0)
        
        # Create figure
        fig, ax = plt.subplots(figsize=(14, 8))
        
        # Create heatmap
        sns.heatmap(pivot_data, 
                   annot=True, 
                   fmt='.0f', 
                   cmap='YlOrRd', 
                   ax=ax,
                   cbar_kws={'label': 'Amount (₹)'})
        
        # Customize
        ax.set_title('Spending Heatmap: Weekday vs Category', fontsize=16, fontweight='bold', pad=20)
        ax.set_xlabel('Category', fontsize=12)
        ax.set_ylabel('Weekday', fontsize=12)
        
        # Save figure
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
        
        return fig
    
    def create_payment_method_chart(self, df, save_path='outputs/charts/payment_methods.png'):
        """Create donut chart for payment method distribution"""
        
        expenses = df[df['Type'] == 'Expense']
        payment_totals = expenses.groupby('Payment_Method')['Amount'].sum().sort_values(ascending=False)
        
        # Create figure
        fig, ax = plt.subplots(figsize=(10, 8))
        
        # Create donut chart
        wedges, texts, autotexts = ax.pie(payment_totals.values, 
                                         labels=payment_totals.index,
                                         autopct='%1.1f%%',
                                         startangle=90,
                                         colors=sns.color_palette("Set2", len(payment_totals)))
        
        # Create donut effect
        centre_circle = plt.Circle((0,0), 0.70, fc='white')
        fig.gca().add_artist(centre_circle)
        
        # Enhance text
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(10)
        
        ax.set_title('Payment Method Distribution', fontsize=16, fontweight='bold', pad=20)
        
        # Save figure
        plt.tight_layout()
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        plt.show()
        
        return fig
    
    def create_interactive_dashboard(self, df, save_path='outputs/charts/interactive_dashboard.html'):
        """Create interactive dashboard using Plotly"""
        
        # Prepare data
        expenses = df[df['Type'] == 'Expense']
        income = df[df['Type'] == 'Income']
        
        # Create subplots
        fig = make_subplots(
            rows=2, cols=2,
            subplot_titles=('Monthly Trends', 'Category Distribution', 
                          'Payment Methods', 'Weekday Spending'),
            specs=[[{"secondary_y": False}, {"type": "pie"}],
                   [{"type": "pie"}, {"type": "bar"}]]
        )
        
        # 1. Monthly Trends
        monthly_expenses = expenses.groupby(df['Date'].dt.to_period('M'))['Amount'].sum()
        monthly_income = income.groupby(df['Date'].dt.to_period('M'))['Amount'].sum()
        
        fig.add_trace(
            go.Scatter(x=monthly_expenses.index.astype(str), y=monthly_expenses.values,
                      mode='lines+markers', name='Expenses', line=dict(color='red')),
            row=1, col=1
        )
        fig.add_trace(
            go.Scatter(x=monthly_income.index.astype(str), y=monthly_income.values,
                      mode='lines+markers', name='Income', line=dict(color='green')),
            row=1, col=1
        )
        
        # 2. Category Distribution
        category_totals = expenses.groupby('Category')['Amount'].sum()
        fig.add_trace(
            go.Pie(labels=category_totals.index, values=category_totals.values,
                   name="Categories"),
            row=1, col=2
        )
        
        # 3. Payment Methods
        payment_totals = expenses.groupby('Payment_Method')['Amount'].sum()
        fig.add_trace(
            go.Pie(labels=payment_totals.index, values=payment_totals.values,
                   name="Payment Methods", hole=0.3),
            row=2, col=1
        )
        
        # 4. Weekday Spending
        weekday_totals = expenses.groupby('Weekday')['Amount'].sum()
        weekday_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        weekday_totals = weekday_totals.reindex(weekday_order, fill_value=0)
        
        fig.add_trace(
            go.Bar(x=weekday_totals.index, y=weekday_totals.values,
                   name="Weekday Spending", marker_color='lightblue'),
            row=2, col=2
        )
        
        # Update layout
        fig.update_layout(
            title_text="Expense Tracker Interactive Dashboard",
            showlegend=True,
            height=800
        )
        
        # Save interactive dashboard
        fig.write_html(save_path)
        fig.show()
        
        return fig
    
    def create_all_visualizations(self, df):
        """Create all visualizations and save them"""
        
        # Create output directories
        import os
        os.makedirs('outputs/charts', exist_ok=True)
        
        print("Creating visualizations...")
        
        # Create all charts
        self.create_category_pie_chart(df)
        print("Category pie chart created")
        
        self.create_monthly_trend_chart(df)
        print("Monthly trend chart created")
        
        self.create_category_bar_chart(df)
        print("Category bar chart created")
        
        self.create_weekday_heatmap(df)
        print("Weekday heatmap created")
        
        self.create_payment_method_chart(df)
        print("Payment method chart created")
        
        self.create_interactive_dashboard(df)
        print("Interactive dashboard created")
        
        print(f"\nAll visualizations saved to outputs/charts/")

if __name__ == "__main__":
    visualizer = ExpenseVisualizer()
    
    # Load cleaned data
    df = visualizer.load_data('data/cleaned_expenses.csv')
    
    if df is not None:
        # Create all visualizations
        visualizer.create_all_visualizations(df)
