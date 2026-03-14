import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Supply Chain Dashboard", layout="wide")

# ---------- Load Data ----------
sales_data = pd.read_csv("cleaned_sales_data.csv")
forecast_data = pd.read_csv("forecast_output.csv")
inventory_data = pd.read_csv("inventory_plan.csv")

# ---------- Convert Dates ----------
sales_data["Date"] = pd.to_datetime(sales_data["Date"])
forecast_data["ds"] = pd.to_datetime(forecast_data["ds"])
inventory_data["Date"] = pd.to_datetime(inventory_data["Date"])

# ---------- Keep only future forecast ----------
future_forecast = forecast_data.tail(12).copy()

# ---------- Helper ----------
def format_millions(value):
    return f"{value/1e6:.2f}M"

# ---------- Business Logic ----------
latest_forecast = inventory_data["Forecasted_Sales"].iloc[-1]
latest_safety_stock = inventory_data["Safety_Stock"].iloc[-1]
latest_reorder_point = inventory_data["Reorder_Point"].iloc[-1]
latest_inventory = inventory_data["Recommended_Inventory"].iloc[-1]

avg_forecast = inventory_data["Forecasted_Sales"].mean()

risk_status = "Low"
risk_color = "#16a34a"
risk_message = "Demand is within a normal expected range."

if latest_forecast > avg_forecast:
    risk_status = "Medium"
    risk_color = "#f59e0b"
    risk_message = "Demand is above average. Monitor replenishment closely."

if latest_forecast > inventory_data["Forecasted_Sales"].quantile(0.9):
    risk_status = "High"
    risk_color = "#dc2626"
    risk_message = "High demand risk detected. Increase monitoring and prepare for possible stockout."

stockout_alert = "No Immediate Alert"
stockout_color = "#16a34a"

if latest_inventory < latest_reorder_point:
    stockout_alert = "Potential Stockout Risk"
    stockout_color = "#dc2626"

# ---------- Sidebar ----------
st.sidebar.header("Dashboard Filters")
show_rows = st.sidebar.slider("Inventory rows to display", 5, 12, 12)

# ---------- Custom CSS ----------
st.markdown(
    """
    <style>
    .summary-box {
        background-color: #111827;
        padding: 20px;
        border-radius: 12px;
        border: 1px solid #374151;
        margin-bottom: 20px;
    }
    .kpi-card {
        padding: 18px;
        border-radius: 14px;
        color: white;
        margin-bottom: 10px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.2);
    }
    .kpi-title {
        font-size: 16px;
        font-weight: 600;
        margin-bottom: 8px;
    }
    .kpi-value {
        font-size: 30px;
        font-weight: 700;
    }
    .section-header {
        font-size: 26px;
        font-weight: 700;
        margin-top: 20px;
        margin-bottom: 10px;
    }
    .alert-box {
        padding: 18px;
        border-radius: 12px;
        color: white;
        font-weight: 600;
        margin-bottom: 16px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- Title ----------
st.title("AI Supply Chain Forecasting and Inventory Optimization Dashboard")

# ---------- Project Summary ----------
st.markdown(
    """
    <div class="summary-box">
        <h3>Project Summary</h3>
        <p>
        This AI-driven supply chain analytics dashboard uses historical Walmart sales data to forecast future demand
        and convert predictions into inventory decisions. It helps businesses improve replenishment planning, reduce
        stockout risk, and make better supply chain decisions using forecasted sales, safety stock, reorder points,
        and recommended inventory levels.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# ---------- Colored KPI Cards ----------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        f"""
        <div class="kpi-card" style="background: linear-gradient(135deg, #2563eb, #1d4ed8);">
            <div class="kpi-title">Forecasted Sales</div>
            <div class="kpi-value">{format_millions(latest_forecast)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        f"""
        <div class="kpi-card" style="background: linear-gradient(135deg, #7c3aed, #6d28d9);">
            <div class="kpi-title">Safety Stock</div>
            <div class="kpi-value">{format_millions(latest_safety_stock)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        f"""
        <div class="kpi-card" style="background: linear-gradient(135deg, #ea580c, #c2410c);">
            <div class="kpi-title">Reorder Point</div>
            <div class="kpi-value">{format_millions(latest_reorder_point)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        f"""
        <div class="kpi-card" style="background: linear-gradient(135deg, #059669, #047857);">
            <div class="kpi-title">Recommended Inventory</div>
            <div class="kpi-value">{format_millions(latest_inventory)}</div>
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------- Risk / Alert Section ----------
st.markdown('<div class="section-header">Demand Risk and Stockout Alerts</div>', unsafe_allow_html=True)

risk_col, stockout_col = st.columns(2)

with risk_col:
    st.markdown(
        f"""
        <div class="alert-box" style="background-color: {risk_color};">
            Demand Risk Level: {risk_status}<br><br>
            {risk_message}
        </div>
        """,
        unsafe_allow_html=True
    )

with stockout_col:
    stockout_msg = (
        "Inventory is below the reorder point. Action may be needed."
        if stockout_alert == "Potential Stockout Risk"
        else "Inventory is currently above the reorder point."
    )
    st.markdown(
        f"""
        <div class="alert-box" style="background-color: {stockout_color};">
            Stockout Alert: {stockout_alert}<br><br>
            {stockout_msg}
        </div>
        """,
        unsafe_allow_html=True
    )

# ---------- Historical vs Forecast Split ----------
st.markdown('<div class="section-header">Historical vs Forecast Sales</div>', unsafe_allow_html=True)

chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("Historical Weekly Sales")
    fig1, ax1 = plt.subplots(figsize=(8, 4))
    ax1.plot(sales_data["Date"], sales_data["Weekly_Sales"])
    ax1.set_title("Historical Sales Trend")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Weekly Sales")
    plt.xticks(rotation=45)
    st.pyplot(fig1)

with chart_col2:
    st.subheader("12-Week Demand Forecast")
    fig2, ax2 = plt.subplots(figsize=(8, 4))
    ax2.plot(future_forecast["ds"], future_forecast["yhat"])
    ax2.fill_between(
        future_forecast["ds"],
        future_forecast["yhat_lower"],
        future_forecast["yhat_upper"],
        alpha=0.2
    )
    ax2.set_title("Forecast with Uncertainty Range")
    ax2.set_xlabel("Date")
    ax2.set_ylabel("Predicted Sales")
    plt.xticks(rotation=45)
    st.pyplot(fig2)

# ---------- Inventory Table ----------
st.markdown('<div class="section-header">Inventory Recommendations</div>', unsafe_allow_html=True)

display_table = inventory_data.tail(show_rows).copy()
display_table["Forecasted_Sales"] = display_table["Forecasted_Sales"].map(format_millions)
display_table["Safety_Stock"] = display_table["Safety_Stock"].map(format_millions)
display_table["Reorder_Point"] = display_table["Reorder_Point"].map(format_millions)
display_table["Recommended_Inventory"] = display_table["Recommended_Inventory"].map(format_millions)

st.dataframe(display_table, use_container_width=True)

# ---------- Download Button ----------
csv = inventory_data.to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Inventory Plan CSV",
    data=csv,
    file_name="inventory_plan.csv",
    mime="text/csv"
)