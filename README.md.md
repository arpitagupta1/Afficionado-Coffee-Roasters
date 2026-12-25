# Sales Trend and Time-Based Performance Analysis for Afficionado Coffee Roasters

## Project Overview

This project analyses coffee shop transaction data for **Afficionado Coffee Roasters** to understand sales performance, product trends, store-level performance, and time-based purchasing patterns.

Python is used for data understanding, cleaning, preprocessing, exploratory data analysis (EDA), and visualization. Microsoft Power BI is used to build an interactive dashboard that presents key sales indicators and business insights.

**Project scope:** This is a historical data analysis and visualization project. It does not implement a machine-learning sales forecasting model.

## Project Objectives

- Understand and explore the coffee shop transaction dataset.
- Clean and preprocess the raw transaction data.
- Analyse overall sales and transaction performance.
- Identify high-performing product categories and products.
- Compare sales performance across store locations.
- Examine sales patterns across different transaction times.
- Create visualizations using Python.
- Develop an interactive Power BI dashboard.
- Present useful business insights and recommendations.

## Dataset Description

The project uses a coffee shop transaction dataset for **2025**.

| Dataset detail | Value |
|---|---:|
| Transaction records | 149,116 |
| Original columns | 11 |
| Columns after preprocessing | 14 |
| Initial missing values | 0 |
| Initial duplicate rows | 0 |
| Dataset year | 2025 |

### Original Dataset Columns

| Column | Description |
|---|---|
| `transaction_id` | Unique transaction identifier |
| `year` | Year of transaction |
| `transaction_time` | Time of transaction |
| `transaction_qty` | Quantity purchased |
| `store_id` | Store identifier |
| `store_location` | Store location |
| `product_id` | Product identifier |
| `unit_price` | Price per unit |
| `product_category` | Product category |
| `product_type` | Type of product |
| `product_detail` | Detailed product name |

## Tools and Technologies

| Tool / Library | Purpose |
|---|---|
| Python | Data analysis and processing |
| Visual Studio Code | Development environment |
| Pandas | Data loading, cleaning, grouping, and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Included in the project environment; no forecasting model is claimed |
| OpenPyXL | Excel file support |
| Microsoft Power BI | Interactive dashboard development |
| CSV | Dataset storage and data exchange |

## Project Methodology

1. **Data Collection:** The transaction dataset was provided in CSV format.
2. **Data Understanding:** Inspected dataset dimensions, columns, sample records, data types, missing values, duplicates, and numerical/categorical attributes.
3. **Data Cleaning and Preprocessing:** Checked data quality, validated data types, prepared additional analytical columns, and calculated sales-related metrics.
4. **Exploratory Data Analysis:** Examined category-wise, product-level, store-wise, hourly, and time-period sales.
5. **Sales Trend Analysis:** Compared sales performance across products, categories, and store locations.
6. **Time-Based Performance Analysis:** Examined transaction activity and sales patterns at different times.
7. **Data Visualization:** Created charts using Matplotlib and Seaborn.
8. **Dashboard Development:** Built interactive report pages in Power BI.
9. **Interpretation:** Reviewed the results and identified business insights.

## Python Visualizations and Findings

The project generated four main charts.

### 1. Category-wise Sales

The category-wise sales chart shows that **Coffee** is the highest-selling category, followed by **Tea**. Bakery and Drinking Chocolate form the next tier. Coffee Beans, Branded items, Loose Tea, Flavours, and Packaged Chocolate contribute comparatively lower sales.

**Business insight:** Coffee and Tea are the two leading categories in the displayed analysis. These categories deserve attention when reviewing product availability and sales performance.

### 2. Hourly Sales Trend

The hourly sales chart shows sales rising sharply from 6:00 AM and reaching the highest point at approximately **10:00 AM**. Sales then drop around 11:00 AM and remain relatively steady through much of the afternoon before declining in the evening.

**Business insight:** The morning period, especially around 8:00–10:00 AM, is an important sales window in the displayed data. Store teams may consider this pattern when planning staffing and product availability.

### 3. Store-wise Sales

The store-wise sales chart shows that **Hell's Kitchen** has the highest sales among the three displayed locations. **Astoria** and **Lower Manhattan** are close behind, with relatively similar totals.

**Business insight:** Sales are relatively close across the three displayed stores. Hell's Kitchen leads, but the differences appear modest in the chart.

### 4. Sales by Time Period

The time-period chart shows that **Morning** generates the highest sales, followed by **Afternoon**, while **Evening** has the lowest sales.

**Business insight:** Morning is the strongest sales period in the displayed analysis. The business can use this pattern when reviewing staffing, preparation, and stock planning across the day.

*The findings above are qualitative interpretations of the supplied charts. Exact amounts should be taken from the underlying analysis output or dashboard rather than estimated from chart images.*

## Power BI Dashboard

The Power BI report contains two pages:

### 1. Sales Overview

The Sales Overview page presents:

- Total Sales
- Total Quantity
- Total Transactions
- Average Order Value
- Sales by Product Category
- Sales Distribution by Category
- Sales by Store Location

### 2. Time Analysis

The Time Analysis page presents:

- Time-based sales performance
- Transaction timing analysis
- Interactive report filters

The dashboard provides a consolidated view of sales performance and allows users to explore the transaction data interactively.

## Setup

### 1. Open the project

Open the project folder in Visual Studio Code.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Windows PowerShell:**

```powershell
.venv\\Scripts\\Activate.ps1
```

If PowerShell blocks activation, allow it for the current terminal process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\\Scripts\\Activate.ps1
```

### 4. Install the required libraries

```bash
pip install pandas numpy matplotlib seaborn scikit-learn openpyxl
```

## Running the Analysis

The project workflow is:

1. Load the source CSV file into a Pandas DataFrame.
2. Inspect the data structure and quality.
3. Clean and preprocess the transaction records.
4. Prepare sales-related metrics and additional analytical columns.
5. Perform exploratory analysis of categories, products, stores, and transaction times.
6. Generate Python charts.
7. Import the prepared data into Power BI and build the dashboard pages.

Run the Python scripts from the project root using the filenames present in your project. The exact script filenames and source-data path should match your local folder structure.

## Dataset and Project Summary

The initial data checks reported:

- 149,116 transaction records.
- 11 original columns.
- No missing values in the initial inspection.
- No duplicate rows in the initial inspection.
- 14 columns after preprocessing.

The analysis examines product-category sales, product performance, store performance, hourly sales, and time-period sales.

## Limitations and Future Scope

- The analysis is based on historical transaction data from 2025.
- The project focuses on descriptive analysis and visualization.
- A machine-learning forecasting model has not been implemented.
- Future work may include sales forecasting, customer segmentation, and additional analysis using more recent transaction data.

## Project Information

- **Project title:** Sales Trend and Time-Based Performance Analysis for Afficionado Coffee Roasters
- **Internship organization:** Unified Mentor
- **Internship domain:** Data Science
- **Project type:** Data Analysis and Visualization
- **Internship period:** 20 June 2026 – 20 December 2026
- **Submitted by:** Arpita Gupta

## References

- Python: https://www.python.org/
- Pandas: https://pandas.pydata.org/docs/
- NumPy: https://numpy.org/doc/
- Matplotlib: https://matplotlib.org/stable/
- Seaborn: https://seaborn.pydata.org/
- Scikit-learn: https://scikit-learn.org/stable/
- Microsoft Power BI: https://www.microsoft.com/en-us/power-platform/products/power-bi
- Visual Studio Code: https://code.visualstudio.com/
