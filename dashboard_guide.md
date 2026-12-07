# Week 6 – Interactive Sales Dashboard Report

## 1. Project Overview
This project presents an interactive sales dashboard using Seaborn and Plotly. It summarizes category performance, price and sales distributions, numerical correlations, quantity-sales relationships and monthly trends.

## 2. Objectives
- Explore and validate the sales dataset.
- Create statistical plots with Seaborn.
- Build at least five different chart types.
- Create a coordinated 2×2 multi-chart dashboard.
- Build interactive Plotly charts with hover information.
- Communicate sales patterns through written insights.

## 3. Dataset Description
The included `sales_data.csv` contains 100 sample records and five columns: Date, Category, Product, Quantity and Sales. The dataset is a generated educational sample, not verified data from an external source. The dashboard derives Month, Month_Num and Unit_Price during analysis.

## 4. Tools and Technologies
Python, Pandas, NumPy, Seaborn, Matplotlib, Plotly and Jupyter Notebook.

## 5. Methodology
1. Load the CSV dataset with Pandas.
2. Convert Date to datetime and numeric fields to numeric types.
3. Remove invalid and duplicate records.
4. Derive month and unit price fields.
5. Create statistical charts using Seaborn.
6. Build a 2×2 subplot layout.
7. Create interactive Plotly charts with hover details.
8. Save visualizations and prepare this report.

## 6. Dashboard Results
- Rows analyzed: **100**
- Total sales: **$93,304.23**
- Number of product categories: **4**
- Highest-revenue category: **Electronics**
- Highest-sales month: **November**
- Top customer segment by sales: **Consumer**
- Highest-revenue product: **Laptop**
- Correlation between quantity and sales: **0.39**

## 7. Interpretation Guide
### 7.1 Category Bar Chart
Compares total sales across categories. Taller bars indicate categories contributing more sales revenue. In this sample, **Electronics** has the highest revenue.

### 7.2 Box Plot
Shows the median, quartiles, spread and potential outliers of unit prices in each category. It helps compare price variation and detect unusually high or low values.

### 7.3 Violin Plot
Shows the distribution density of sales values. Wider areas indicate values that occur more frequently. The inner quartile marks help compare the central distribution across groups.

### 7.4 Correlation Heatmap
Displays pairwise correlations among numeric fields. Values closer to +1 indicate positive linear association, values closer to -1 indicate negative association, and values near zero indicate weak linear association. Correlation does not prove causation.

### 7.5 Scatter Plot
Shows the relationship between quantity and sales. Each point represents a record and the category legend helps compare product groups.

### 7.6 Monthly Line Chart
Shows changes in sales across months and helps identify peaks and slower periods. It can support inventory and promotional planning.

### 7.7 Interactive Plotly Dashboard
The HTML dashboard combines category sales, monthly trend, category share and top products. Hovering over marks reveals exact values and labels.

## 8. Business Insights
1. **Electronics** is the highest-revenue category in this sample and deserves attention in stock and campaign planning.
2. **November** is the strongest month by sales, which can guide future seasonal promotions after validation with larger data.
3. Segment-level differences suggest marketing messages can be adapted to customer groups.
4. Box and violin plots reveal variation that averages alone may hide.
5. Quantity and sales are positively related in this generated dataset (correlation 0.39); this is an association, not proof of cause.

## 9. Technical Details
- Seaborn `barplot()` for category aggregation.
- Seaborn `boxplot()` and `violinplot()` for distribution analysis.
- Seaborn `heatmap()` for correlation visualization.
- Seaborn `scatterplot()` for two-variable analysis.
- Seaborn `lineplot()` for monthly trends.
- Matplotlib `subplots()` for a 2×2 dashboard.
- Plotly `graph_objects` and `make_subplots()` for interactive HTML output.
- Pandas `groupby()` and `corr()` for summaries and correlation calculations.

## 10. Setup Instructions
1. Install Python 3.10 or later.
2. Extract the project ZIP and open the folder in VS Code.
3. Create a virtual environment: `python -m venv .venv`
4. Activate on Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
5. Install dependencies: `pip install -r requirements.txt`
6. Run `python dashboard.py`.
7. Open `visualizations/interactive_dashboard.html` in a browser.
8. To use the notebook, run `jupyter notebook` and open `dashboard.ipynb`.

## 11. Testing and Validation
| Test | Condition | Expected result |
|---|---|---|
| T1 | Dataset file exists | CSV loads |
| T2 | Dataset empty | Validation error |
| T3 | Required column missing | Clear validation error |
| T4 | Invalid date or numeric value | Invalid row is removed |
| T5 | Duplicate row | Duplicate is removed |
| T6 | Valid 100-row dataset | Summary and plots are generated |
| T7 | Interactive dashboard creation | HTML dashboard is saved |
| T8 | Notebook code syntax | All code cells parse |

## 12. Limitations
The dataset is synthetic and small. It is suitable for demonstrating visualization techniques, not making real commercial decisions. Interactive Plotly output requires a browser. The static and interactive visualizations are based on the same sample data, and the derived Unit_Price is Sales divided by Quantity.

## 13. Conclusion
The project demonstrates a complete sales visualization workflow with Seaborn, Matplotlib and Plotly. Statistical plots reveal distributions and relationships, while interactive charts support exploration of sales performance.

## 14. Future Scope
- Connect to a live database or verified business dataset.
- Add customer-level and regional dimensions.
- Add date filters and dropdown controls to the dashboard.
- Deploy the dashboard using Streamlit or Dash.
- Add forecasting and anomaly detection.
