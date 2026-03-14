import pandas as pd
import matplotlib.pyplot as plt

# Load Excel dataset
data = pd.read_excel("Walmart Data Analysis and Forcasting.xlsx")

# Show first 5 rows
print("First 5 rows:")
print(data.head())

# Show column names
print("\nColumn names:")
print(data.columns)

# Check missing values
print("\nMissing values:")
print(data.isnull().sum())

# Convert Date column to datetime
data['Date'] = pd.to_datetime(data['Date'])

# Fill missing values
data = data.ffill()

# Create time features
data['Year'] = data['Date'].dt.year
data['Month'] = data['Date'].dt.month
data['Week'] = data['Date'].dt.isocalendar().week
data['DayOfWeek'] = data['Date'].dt.dayofweek

# Aggregate sales by date
sales_data = data.groupby('Date')['Weekly_Sales'].sum().reset_index()

# Show cleaned data
print("\nCleaned sales data:")
print(sales_data.head())

# Save cleaned data
sales_data.to_csv("cleaned_sales_data.csv", index=False)

# Plot sales trend
plt.figure(figsize=(12, 6))
plt.plot(sales_data['Date'], sales_data['Weekly_Sales'])
plt.title("Sales Trend Over Time")
plt.xlabel("Date")
plt.ylabel("Weekly Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()