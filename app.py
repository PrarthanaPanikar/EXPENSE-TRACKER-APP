import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import seaborn as sns
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Set page config
st.set_page_config(
    page_title="Expense Tracker Dashboard",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2E86AB;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem 0;
    }
    .insight-box {
        background-color: #e8f4fd;
        padding: 1rem;
        border-radius: 10px;
        border-left: 5px solid #2E86AB;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

class ExpenseTrackerApp:
    def __init__(self):
        self.df = None
        self.load_data()
    
    def load_data(self):
        """Load and prepare data"""
        try:
            self.df = pd.read_csv('data/cleaned_expenses.csv')
            self.df['Date'] = pd.to_datetime(self.df['Date'])
            self.df['Month'] = self.df['Date'].dt.month_name()
            self.df['Year_Month'] = self.df['Date'].dt.to_period('M')
        except FileNotFoundError:
            st.error("Data file not found. Please run the data generation first.")
            st.stop()
    
    def display_header(self):
        """Display app header"""
        st.markdown('<h1 class="main-header">💰 Expense Tracker Dashboard</h1>', unsafe_allow_html=True)
        st.markdown("---")
    
    def display_kpi_metrics(self):
        """Display key performance indicators"""
        expenses = self.df[self.df['Type'] == 'Expense']
        income = self.df[self.df['Type'] == 'Income']
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            total_expense = expenses['Amount'].sum()
            st.metric("Total Expenses", f"₹{total_expense:,.2f}")
        
        with col2:
            total_income = income['Amount'].sum()
            st.metric("Total Income", f"₹{total_income:,.2f}")
        
        with col3:
            savings = total_income - total_expense
            savings_rate = (savings / total_income * 100) if total_income > 0 else 0
            st.metric("Net Savings", f"₹{savings:,.2f}")
        
        with col4:
            st.metric("Savings Rate", f"{savings_rate:.1f}%")
    
    def display_filters(self):
        """Display sidebar filters"""
        st.sidebar.header("🔍 Filters")
        
        # Date range filter
        min_date = self.df['Date'].min().date()
        max_date = self.df['Date'].max().date()
        
        date_range = st.sidebar.date_input(
            "Select Date Range",
            value=[min_date, max_date],
            min_value=min_date,
            max_value=max_date
        )
        
        # Category filter
        categories = self.df['Category'].unique()
        selected_categories = st.sidebar.multiselect(
            "Select Categories",
            options=categories,
            default=categories
        )
        
        # Transaction type filter
        transaction_type = st.sidebar.selectbox(
            "Transaction Type",
            options=["All", "Expense", "Income"],
            index=0
        )
        
        # Payment method filter
        payment_methods = self.df['Payment_Method'].unique()
        selected_payment_methods = st.sidebar.multiselect(
            "Select Payment Methods",
            options=payment_methods,
            default=payment_methods
        )
        
        return date_range, selected_categories, transaction_type, selected_payment_methods
    
    def apply_filters(self, date_range, selected_categories, transaction_type, selected_payment_methods):
        """Apply filters to the data"""
        filtered_df = self.df.copy()
        
        # Date filter
        if len(date_range) == 2:
            start_date = pd.to_datetime(date_range[0])
            end_date = pd.to_datetime(date_range[1])
            filtered_df = filtered_df[(filtered_df['Date'] >= start_date) & (filtered_df['Date'] <= end_date)]
        
        # Category filter
        filtered_df = filtered_df[filtered_df['Category'].isin(selected_categories)]
        
        # Transaction type filter
        if transaction_type != "All":
            filtered_df = filtered_df[filtered_df['Type'] == transaction_type]
        
        # Payment method filter
        filtered_df = filtered_df[filtered_df['Payment_Method'].isin(selected_payment_methods)]
        
        return filtered_df
    
    def display_category_analysis(self, filtered_df):
        """Display category-wise analysis"""
        st.subheader("📊 Category Analysis")
        
        expenses = filtered_df[filtered_df['Type'] == 'Expense']
        category_totals = expenses.groupby('Category')['Amount'].sum().sort_values(ascending=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Pie chart
            fig_pie = px.pie(
                values=category_totals.values,
                names=category_totals.index,
                title="Expense Distribution by Category"
            )
            st.plotly_chart(fig_pie, use_container_width=True)
        
        with col2:
            # Bar chart
            fig_bar = px.bar(
                x=category_totals.values,
                y=category_totals.index,
                orientation='h',
                title="Total Spending by Category",
                labels={'x': 'Amount (₹)', 'y': 'Category'}
            )
            fig_bar.update_layout(height=400)
            st.plotly_chart(fig_bar, use_container_width=True)
    
    def display_trend_analysis(self, filtered_df):
        """Display trend analysis"""
        st.subheader("📈 Trend Analysis")
        
        # Monthly trends
        expenses = filtered_df[filtered_df['Type'] == 'Expense']
        income = filtered_df[filtered_df['Type'] == 'Income']
        
        monthly_expenses = expenses.groupby(expenses['Date'].dt.to_period('M'))['Amount'].sum()
        monthly_income = income.groupby(income['Date'].dt.to_period('M'))['Amount'].sum()
        
        # Create combined dataframe
        trend_df = pd.DataFrame({
            'Expenses': monthly_expenses,
            'Income': monthly_income
        }).fillna(0)
        
        # Line chart
        fig_trend = go.Figure()
        
        fig_trend.add_trace(go.Scatter(
            x=trend_df.index.astype(str),
            y=trend_df['Expenses'],
            mode='lines+markers',
            name='Expenses',
            line=dict(color='red', width=3)
        ))
        
        fig_trend.add_trace(go.Scatter(
            x=trend_df.index.astype(str),
            y=trend_df['Income'],
            mode='lines+markers',
            name='Income',
            line=dict(color='green', width=3)
        ))
        
        fig_trend.update_layout(
            title="Monthly Income vs Expenses Trend",
            xaxis_title="Month",
            yaxis_title="Amount (₹)",
            height=400
        )
        
        st.plotly_chart(fig_trend, use_container_width=True)
    
    def display_payment_analysis(self, filtered_df):
        """Display payment method analysis"""
        st.subheader("💳 Payment Method Analysis")
        
        expenses = filtered_df[filtered_df['Type'] == 'Expense']
        payment_totals = expenses.groupby('Payment_Method')['Amount'].sum().sort_values(ascending=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Donut chart
            fig_donut = px.pie(
                values=payment_totals.values,
                names=payment_totals.index,
                title="Payment Method Distribution",
                hole=0.3
            )
            st.plotly_chart(fig_donut, use_container_width=True)
        
        with col2:
            # Payment method stats
            payment_stats = expenses.groupby('Payment_Method').agg({
                'Amount': ['sum', 'mean', 'count']
            }).round(2)
            payment_stats.columns = ['Total', 'Average', 'Count']
            payment_stats = payment_stats.sort_values('Total', ascending=False)
            
            st.write("**Payment Method Statistics**")
            st.dataframe(payment_stats, use_container_width=True)
    
    def display_insights(self, filtered_df):
        """Generate and display insights"""
        st.subheader("💡 Insights & Recommendations")
        
        expenses = filtered_df[filtered_df['Type'] == 'Expense']
        income = filtered_df[filtered_df['Type'] == 'Income']
        
        total_expense = expenses['Amount'].sum()
        total_income = income['Amount'].sum()
        savings_rate = ((total_income - total_expense) / total_income * 100) if total_income > 0 else 0
        
        insights = []
        
        # Savings rate insight
        if savings_rate < 10:
            insights.append({
                "type": "⚠️ Warning",
                "message": f"Low savings rate of {savings_rate:.1f}%. Consider reducing expenses."
            })
        elif savings_rate > 30:
            insights.append({
                "type": "✅ Excellent",
                "message": f"Great savings rate of {savings_rate:.1f}%. Consider investing surplus."
            })
        
        # Top spending category
        category_totals = expenses.groupby('Category')['Amount'].sum()
        if len(category_totals) > 0:
            top_category = category_totals.idxmax()
            top_percentage = (category_totals.max() / total_expense) * 100
            
            if top_percentage > 40:
                insights.append({
                    "type": "📊 High Spending",
                    "message": f"{top_category} accounts for {top_percentage:.1f}% of expenses."
                })
        
        # Display insights
        for insight in insights:
            st.markdown(f"""
            <div class="insight-box">
                <strong>{insight['type']}</strong><br>
                {insight['message']}
            </div>
            """, unsafe_allow_html=True)
    
    def display_data_table(self, filtered_df):
        """Display filtered data table"""
        st.subheader("📋 Transaction Details")
        
        # Show summary statistics
        with st.expander("📊 Summary Statistics"):
            expenses = filtered_df[filtered_df['Type'] == 'Expense']
            income = filtered_df[filtered_df['Type'] == 'Income']
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Expense Summary**")
                st.write(f"Total: ₹{expenses['Amount'].sum():,.2f}")
                st.write(f"Average: ₹{expenses['Amount'].mean():,.2f}")
                st.write(f"Transactions: {len(expenses)}")
            
            with col2:
                st.write("**Income Summary**")
                st.write(f"Total: ₹{income['Amount'].sum():,.2f}")
                st.write(f"Average: ₹{income['Amount'].mean():,.2f}")
                st.write(f"Transactions: {len(income)}")
        
        # Show data table
        display_df = filtered_df[['Date', 'Category', 'Description', 'Amount', 'Type', 'Payment_Method']].copy()
        display_df['Date'] = display_df['Date'].dt.strftime('%Y-%m-%d')
        display_df['Amount'] = display_df['Amount'].apply(lambda x: f"₹{x:,.2f}")
        
        st.dataframe(display_df, use_container_width=True, height=300)
    
    def run(self):
        """Run the Streamlit app"""
        self.display_header()
        
        # Get filters
        date_range, selected_categories, transaction_type, selected_payment_methods = self.display_filters()
        
        # Apply filters
        filtered_df = self.apply_filters(date_range, selected_categories, transaction_type, selected_payment_methods)
        
        # Display KPIs
        self.display_kpi_metrics()
        
        # Display visualizations
        self.display_category_analysis(filtered_df)
        self.display_trend_analysis(filtered_df)
        self.display_payment_analysis(filtered_df)
        self.display_insights(filtered_df)
        self.display_data_table(filtered_df)

# Run the app
if __name__ == "__main__":
    app = ExpenseTrackerApp()
    app.run()
