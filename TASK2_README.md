# Task 2: Exploratory Data Analysis (EDA)

## Objective
To explore the Retail Sales Dataset using descriptive statistics, identify trends and distributions, detect outliers, and understand relationships between variables.

## Dataset Overview
- Total Records: 1,000
- Total Columns: 9
- Missing Values: 0
- Duplicate Records: 0

## Tools Used
- Python
- Pandas
- Matplotlib
- Seaborn

## Analysis Performed
- Descriptive statistics
- Categorical analysis
- Sales analysis by product category and month
- Outlier detection using the IQR method
- Correlation analysis
- Data visualization

## Key Findings
- Electronics generated the highest total sales among all product categories.
- May recorded the highest monthly sales.
- No outliers were detected in Total Amount using the IQR method.
- Q1 was 60, Q3 was 900, and the IQR was 840.
- Price per Unit has a strong positive correlation with Total Amount (0.85).
- Quantity has a moderate positive correlation with Total Amount (0.37).
- Age has almost no correlation with Total Amount (-0.06).

## Visualizations
- Age Distribution
- Total Amount Outlier Detection
- Quantity vs Total Amount
- Correlation Heatmap

## Conclusion
The analysis shows that product price is the strongest factor influencing total sales value, while customer age has very little impact on purchase amount.