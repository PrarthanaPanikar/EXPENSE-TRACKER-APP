# Expense Tracker App - Data Science Project

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.25+-red.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

A comprehensive data science project for expense tracking, analysis, and visualization with interactive dashboard. This project demonstrates real-world financial data analysis capabilities using Python, Pandas, and modern visualization tools.

## Overview

The Expense Tracker App is a data-driven system that helps users track, categorize, and analyze their financial transactions. Built with industry-standard tools and best practices, this project showcases expertise in data science, financial analysis, and interactive dashboard development.

## Features

- **Synthetic Data Generation**: Realistic expense data with multiple categories and payment methods
- **Data Cleaning Pipeline**: Comprehensive data preprocessing and validation
- **Advanced Analytics**: Category analysis, trend detection, and anomaly identification
- **Interactive Visualizations**: Multiple chart types including pie charts, bar charts, and heatmaps
- **Web Dashboard**: Real-time Streamlit dashboard with filters and KPI metrics
- **Insights Engine**: Automated recommendations and financial health assessment

## Tech Stack

- **Data Processing**: Python, Pandas, NumPy
- **Visualization**: Matplotlib, Seaborn, Plotly
- **Web Dashboard**: Streamlit
- **Data Storage**: CSV files, SQLite (optional)
- **Development**: Jupyter Notebooks, Git

## Project Structure

```
Expense-Tracker-App/
|
|-- data/                          # Raw and processed datasets
|   |-- raw_expenses.csv           # Original synthetic data
|   |-- cleaned_expenses.csv       # Processed data
|
|-- src/                           # Source code files
|   |-- data_generator.py          # Generate synthetic expenses
|   |-- data_cleaner.py            # Data cleaning functions
|   |-- analyzer.py                # Analysis functions
|   |-- visualizer.py              # Visualization functions
|   |-- app.py                     # Streamlit dashboard
|
|-- outputs/                       # Generated outputs
|   |-- charts/                    # Saved charts
|   |-- insights.txt               # Key findings
|
|-- notebooks/                     # Jupyter notebooks
|   |-- 01_data_generation.ipynb
|   |-- 02_data_cleaning.ipynb
|   |-- 03_exploratory_analysis.ipynb
|   |-- 04_visualization.ipynb
|
|-- images/                        # Documentation images
|-- README.md                      # Project documentation
|-- requirements.txt               # Python dependencies
|-- main.py                        # Main execution script
```

## Installation

### Prerequisites
- Python 3.8 or higher
- 4GB RAM minimum
- 2GB free disk space

### Setup Instructions

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/expense-tracker-app-data-science.git
cd expense-tracker-app-data-science
```

2. **Create virtual environment**
```bash
# Windows
python -m venv expense_tracker_env
expense_tracker_env\Scripts\activate

# Mac/Linux
python3 -m venv expense_tracker_env
source expense_tracker_env/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Usage

### Quick Start

**Run complete pipeline:**
```bash
python main.py
```

**Launch interactive dashboard:**
```bash
streamlit run src/app.py
```

### Individual Components

```bash
# Generate synthetic data
python src/data_generator.py

# Clean and preprocess data
python src/data_cleaner.py

# Run analysis
python src/analyzer.py

# Create visualizations
python src/visualizer.py
```

### Jupyter Notebooks

```bash
# Launch Jupyter
jupyter notebook

# Open notebooks and run cells step by step
```

## Data Categories

The system tracks expenses across 8 main categories:

- **Food**: Restaurant, Groceries, Coffee, Fast Food, Delivery
- **Transport**: Uber, Bus, Metro, Petrol, Auto, Train
- **Bills**: Electricity, Water, Internet, Phone, Rent, Gas
- **Entertainment**: Movies, Games, Concert, Subscription, Books
- **Shopping**: Clothes, Electronics, Home, Personal Care
- **Health**: Medicine, Doctor, Gym, Insurance
- **Education**: Course, Books, Stationery, Online Learning
- **Income**: Salary, Freelance, Investment, Gift, Refund

## Analysis Features

### Category Analysis
- Total spending by category
- Average transaction amounts
- Transaction frequency
- Percentage distribution

### Trend Analysis
- Monthly income vs expense trends
- Seasonal spending patterns
- Growth rate calculations
- Moving averages

### Anomaly Detection
- High spending alerts (> 3 std dev)
- Category anomalies (> 5x category avg)
- Unusual transaction patterns
- Budget threshold warnings

### Insights Generation
- Savings rate assessment
- Spending pattern analysis
- Budget recommendations
- Financial health scoring

## Visualizations

The project generates multiple types of visualizations:

1. **Category Pie Chart**: Expense distribution by category
2. **Monthly Trend Chart**: Income vs expenses over time
3. **Category Bar Chart**: Total spending by category
4. **Weekday Heatmap**: Spending patterns by day and category
5. **Payment Method Chart**: Payment preference distribution
6. **Interactive Dashboard**: Real-time web interface

## Sample Output

### Data Summary
```
Total Records: 1000
Date Range: 2023-01-01 to 2024-04-17
Categories: 8
Payment Methods: 5
Total Expense: $2,930,825
Total Income: $3,577,580
Net Savings: $646,756
Savings Rate: 18.1%
```

### Key Insights
- **Financial Health**: Good savings rate of 18.1%
- **Top Category**: Bills account for 35.2% of expenses
- **Trend Alert**: Expenses increased by 15% in recent months
- **Payment Preference**: Card payments dominate at 40%

## Dashboard Features

### Interactive Filters
- Date range selection
- Category filtering
- Transaction type (Income/Expense)
- Payment method selection

### Real-time Metrics
- Total expenses and income
- Net savings and savings rate
- Average transaction amounts
- Transaction counts

### Visual Analytics
- Interactive charts with hover details
- Drill-down capabilities
- Export functionality
- Responsive design

## Industry Applications

This project demonstrates skills relevant to:
- **FinTech Companies**: Expense tracking, budgeting apps
- **Banking**: Transaction analysis, customer insights
- **Insurance**: Spending pattern analysis, risk assessment
- **E-commerce**: Customer behavior analysis
- **Consulting**: Financial advisory, cost optimization

## Interview Preparation

This project showcases expertise in:
- Data analysis and manipulation with Pandas
- Statistical analysis and anomaly detection
- Data visualization best practices
- Web application development with Streamlit
- Financial modeling and insights generation
- Project structure and code organization

## Future Improvements

- **Machine Learning**: Spending prediction models
- **Real-time Integration**: Bank API connections
- **Mobile App**: React Native or Flutter implementation
- **Budget Alerts**: Automated notifications
- **Multi-user Support**: User authentication and data isolation
- **Advanced Analytics**: Cohort analysis, segmentation

## Troubleshooting

### Common Issues

1. **Unicode Encoding Error**
   - Solution: Ensure Python terminal supports UTF-8 encoding
   - Windows: Use `chcp 65001` before running

2. **Module Not Found**
   - Solution: Activate virtual environment
   - Reinstall dependencies: `pip install -r requirements.txt`

3. **Streamlit Not Starting**
   - Solution: Check port availability
   - Use different port: `streamlit run src/app.py --server.port 8502`

4. **Memory Issues**
   - Solution: Reduce dataset size in data_generator.py
   - Close other applications to free memory

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Inspired by real-world expense tracking applications
- Built with industry-standard data science tools
- Designed for educational and portfolio purposes

## Contact

For questions or suggestions, please:
- Create an issue on GitHub
- Connect on LinkedIn
- Email: your.email@example.com

---

**Note**: This project uses synthetic data for demonstration purposes. No real financial information is used or stored.
