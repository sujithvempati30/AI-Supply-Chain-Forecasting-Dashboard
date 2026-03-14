import pandas as pd

# Load forecast output
forecast = pd.read_csv("forecast_output.csv")

# Keep future forecast rows only
future_forecast = forecast.tail(12).copy()

# Assumptions
lead_time_weeks = 2
service_factor = 1.65   # ~95% service level
avg_std_dev = (future_forecast["yhat_upper"] - future_forecast["yhat"]).mean()

# Inventory calculations
future_forecast["Safety_Stock"] = service_factor * avg_std_dev
future_forecast["Reorder_Point"] = (future_forecast["yhat"] * lead_time_weeks) + future_forecast["Safety_Stock"]
future_forecast["Recommended_Inventory"] = future_forecast["yhat"] + future_forecast["Safety_Stock"]

# Select final columns
inventory_plan = future_forecast[[
    "ds", "yhat", "Safety_Stock", "Reorder_Point", "Recommended_Inventory"
]]

# Rename for readability
inventory_plan = inventory_plan.rename(columns={
    "ds": "Date",
    "yhat": "Forecasted_Sales"
})

print(inventory_plan)
inventory_plan.to_csv("inventory_plan.csv", index=False)

print("\nInventory plan saved as inventory_plan.csv")