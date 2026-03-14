# dashboard.py

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px
from plotly.subplots import make_subplots
import plotly.graph_objects as go
import os


if not os.path.exists("visualizations"):
    os.makedirs("visualizations")


df = pd.read_csv("sales_data.csv")

# Convert date
df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.strftime("%Y-%m")

# Seaborn theme
sns.set(style="whitegrid", palette="Set2")


plt.figure(figsize=(8,5))
sns.barplot(x="Product", y="Total_Sales", data=df)
plt.title("Total Sales by Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/product_sales_bar.png")
plt.close()


plt.figure(figsize=(8,5))
sns.boxplot(x="Product", y="Price", data=df)
plt.title("Price Distribution by Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/price_boxplot.png")
plt.close()


plt.figure(figsize=(8,5))
sns.violinplot(x="Product", y="Quantity", data=df)
plt.title("Quantity Distribution by Product")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/quantity_violin.png")
plt.close()


plt.figure(figsize=(6,5))
corr = df[["Quantity","Price","Total_Sales"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Sales Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png")
plt.close()


monthly_sales = df.groupby("Month")["Total_Sales"].sum().reset_index()
product_sales = df.groupby("Product")["Total_Sales"].sum().reset_index()
region_sales = df.groupby("Region")["Total_Sales"].sum().reset_index()


fig1 = px.line(
    monthly_sales,
    x="Month",
    y="Total_Sales",
    title="Monthly Sales Trend",
    markers=True
)

fig1.write_html("visualizations/monthly_sales.html")


fig2 = px.bar(
    product_sales,
    x="Product",
    y="Total_Sales",
    color="Product",
    title="Product Performance"
)

fig2.write_html("visualizations/product_performance.html")


fig3 = px.pie(
    region_sales,
    names="Region",
    values="Total_Sales",
    title="Sales by Region"
)

fig3.write_html("visualizations/region_sales.html")


fig4 = px.scatter(
    df,
    x="Price",
    y="Quantity",
    color="Product",
    size="Total_Sales",
    hover_data=["Region"],
    title="Price vs Quantity Sales"
)

fig4.write_html("visualizations/price_quantity_scatter.html")


dashboard = make_subplots(
    rows=2,
    cols=2,
    subplot_titles=(
        "Monthly Sales Trend",
        "Product Sales",
        "Regional Distribution",
        "Price vs Quantity"
    ),
    specs=[[{"type": "xy"}, {"type": "xy"}],
           [{"type": "domain"}, {"type": "xy"}]]
)

dashboard.add_trace(
    go.Scatter(
        x=monthly_sales["Month"],
        y=monthly_sales["Total_Sales"],
        mode="lines+markers"
    ),
    row=1, col=1
)

dashboard.add_trace(
    go.Bar(
        x=product_sales["Product"],
        y=product_sales["Total_Sales"]
    ),
    row=1, col=2
)

dashboard.add_trace(
    go.Pie(
        labels=region_sales["Region"],
        values=region_sales["Total_Sales"]
    ),
    row=2, col=1
)

dashboard.add_trace(
    go.Scatter(
        x=df["Price"],
        y=df["Quantity"],
        mode="markers"
    ),
    row=2, col=2
)

dashboard.update_layout(
    title="Interactive Sales Dashboard",
    height=800,
    width=1000
)

dashboard.write_html("visualizations/sales_dashboard.html")

print("Dashboard created successfully!")