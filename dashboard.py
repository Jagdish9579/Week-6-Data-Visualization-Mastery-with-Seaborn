"""Week 6: Interactive Sales Dashboard using Seaborn and Plotly."""
from pathlib import Path
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "sales_data.csv"
OUT = ROOT / "visualizations"

def load_and_validate(path=DATA):
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")
    data = pd.read_csv(path)
    required = {"Date", "Category", "Product", "Quantity", "Sales"}
    missing = required - set(data.columns)
    if data.empty:
        raise ValueError("Dataset is empty.")
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    data["Date"] = pd.to_datetime(data["Date"], errors="coerce")
    data["Quantity"] = pd.to_numeric(data["Quantity"], errors="coerce")
    data["Sales"] = pd.to_numeric(data["Sales"], errors="coerce")
    data = data.dropna(subset=["Date", "Category", "Product", "Quantity", "Sales"])
    data = data[(data["Quantity"] > 0) & (data["Sales"] >= 0)].drop_duplicates()
    if data.empty:
        raise ValueError("No valid rows after cleaning.")
    data["Month"] = data["Date"].dt.strftime("%b")
    data["Month_Num"] = data["Date"].dt.month
    data["Unit_Price"] = data["Sales"] / data["Quantity"]
    return data

def create_seaborn_charts(data):
    OUT.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid")
    plt.figure(figsize=(8, 5))
    sns.barplot(data=data, x="Category", y="Sales", hue="Category",
                estimator="sum", errorbar=None, legend=False)
    plt.title("Total Sales by Category")
    plt.tight_layout()
    plt.savefig(OUT / "01_sales_by_category.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.boxplot(data=data, x="Category", y="Unit_Price", hue="Category", legend=False)
    plt.title("Unit Price Distribution by Category")
    plt.tight_layout()
    plt.savefig(OUT / "02_price_boxplot.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.violinplot(data=data, x="Category", y="Sales", hue="Category",
                   inner="quartile", cut=0, legend=False)
    plt.title("Sales Distribution by Category")
    plt.tight_layout()
    plt.savefig(OUT / "03_sales_violinplot.png", dpi=160)
    plt.close()

    corr = data[["Quantity", "Sales", "Unit_Price", "Month_Num"]].corr()
    plt.figure(figsize=(7, 5))
    sns.heatmap(corr, annot=True, cmap="coolwarm", center=0, fmt=".2f")
    plt.title("Sales Data Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(OUT / "04_correlation_heatmap.png", dpi=160)
    plt.close()

    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=data, x="Quantity", y="Sales", hue="Category")
    plt.title("Quantity vs Sales")
    plt.tight_layout()
    plt.savefig(OUT / "05_quantity_sales_scatter.png", dpi=160)
    plt.close()

def create_interactive_dashboard(data):
    OUT.mkdir(exist_ok=True)
    category = data.groupby("Category", as_index=False)["Sales"].sum()
    monthly = data.groupby("Month_Num", as_index=False)["Sales"].sum().sort_values("Month_Num")
    monthly["Month"] = monthly["Month_Num"].apply(
        lambda x: pd.Timestamp(2025, int(x), 1).strftime("%b"))
    region = data.groupby("Category", as_index=False)["Sales"].sum()
    product = data.groupby("Product", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    fig = make_subplots(rows=2, cols=2,
        subplot_titles=("Category Sales", "Monthly Trend", "Category Share", "Top Products"),
        specs=[[{"type": "bar"}, {"type": "scatter"}], [{"type": "pie"}, {"type": "bar"}]])
    fig.add_trace(go.Bar(x=category.Category, y=category.Sales, name="Category",
        hovertemplate="%{x}: $%{y:,.2f}<extra></extra>"), row=1, col=1)
    fig.add_trace(go.Scatter(x=monthly.Month, y=monthly.Sales, mode="lines+markers",
        name="Monthly", hovertemplate="%{x}: $%{y:,.2f}<extra></extra>"), row=1, col=2)
    fig.add_trace(go.Pie(labels=region.Category, values=region.Sales), row=2, col=1)
    fig.add_trace(go.Bar(x=product.Product.head(8), y=product.Sales.head(8),
        name="Products"), row=2, col=2)
    fig.update_layout(title="Interactive Sales Dashboard", height=800,
                      template="plotly_white", showlegend=False)
    fig.write_html(OUT / "interactive_dashboard.html", include_plotlyjs="cdn")

def main():
    data = load_and_validate()
    create_seaborn_charts(data)
    create_interactive_dashboard(data)
    print("INTERACTIVE SALES DASHBOARD")
    print(f"Rows analyzed: {len(data)}")
    print(f"Total sales: ${data['Sales'].sum():,.2f}")
    print(f"Categories: {data['Category'].nunique()}")
    print(f"Top category: {data.groupby('Category')['Sales'].sum().idxmax()}")
    print("Static charts and interactive_dashboard.html created in visualizations/.")
if __name__ == "__main__":
    main()
