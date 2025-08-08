import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("ecommerce_sales.csv")

# Convert date
df['OrderDate'] = pd.to_datetime(df['OrderDate'])

# Add Month-Year column
df['Month'] = df['OrderDate'].dt.to_period('M')

# Monthly Sales Trend
monthly_sales = df.groupby('Month')['Sales'].sum()

plt.figure(figsize=(10, 4))
monthly_sales.plot()
plt.title('Monthly Sales Trend')
plt.ylabel('Sales')
plt.grid(True)
plt.show()

# Sales by Category
plt.figure(figsize=(6, 4))
sns.barplot(data=df, x='Category', y='Sales', estimator=sum)
plt.title('Sales by Category')
plt.show()

# Top 5 Products
top_products = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).head(5)
top_products.plot(kind='bar', title='Top 5 Products by Sales')
plt.ylabel('Sales')
plt.show()

# Region-wise Sales Heatmap
pivot = df.pivot_table(index='Region', columns='Category', values='Sales', aggfunc='sum')
sns.heatmap(pivot, annot=True, fmt=".0f", cmap='YlGnBu')
plt.title('Sales by Region & Category')
plt.show()