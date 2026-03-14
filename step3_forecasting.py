import pandas as pd
from prophet import Prophet
import matplotlib.pyplot as plt

# Load cleaned data
sales_data = pd.read_csv("cleaned_sales_data.csv")

# Prophet needs columns named ds and y
sales_data = sales_data.rename(columns={"Date": "ds", "Weekly_Sales": "y"})

# Convert ds to datetime
sales_data["ds"] = pd.to_datetime(sales_data["ds"])

# Create and train model
model = Prophet()
model.fit(sales_data)

# Make future dates for next 12 weeks
future = model.make_future_dataframe(periods=12, freq="W")

# Forecast
forecast = model.predict(future)

# Show forecast columns
print(forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].tail(12))

# Save forecast
forecast[["ds", "yhat", "yhat_lower", "yhat_upper"]].to_csv("forecast_output.csv", index=False)

# Plot forecast
fig1 = model.plot(forecast)
plt.title("Demand Forecast for Next 12 Weeks")
plt.xlabel("Date")
plt.ylabel("Predicted Sales")
plt.show()