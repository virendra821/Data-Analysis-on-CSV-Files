import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("sales_data.csv")

print("First 5 rows of the dataset:")
print(data.head())
print("\nDataset Information:")
print(data.info())
print("\nStatistical Summary:")
print(data.describe())

sales_by_product = data.groupby('Product')['Sales'].sum()

print("\nTotal Sales per Product:")
print(sales_by_product)

sales_by_region = data.groupby('Region')['Sales'].sum()

print("\nTotal Sales per Region:")
print(sales_by_region)

plt.figure(figsize=(8,5))
sales_by_product.plot(kind='bar', color='skyblue')
plt.title('Total Sales by Product')
plt.xlabel('Product')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()

plt.figure(figsize=(8,5))
sales_by_region.plot(kind='bar', color='lightgreen')
plt.title('Total Sales by Region')
plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()

plt.show()
