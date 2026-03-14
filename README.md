# AI-Supply-Chain-Forecasting-Dashboard
AI-based demand forecasting and inventory optimization dashboard built with Python and Streamlit. Uses historical retail sales data to predict demand, calculate safety stock and reorder points, and provide supply chain insights through an interactive analytics dashboard.
AI Supply Chain Forecasting and Inventory Optimization Dashboard
Overview

This project demonstrates an AI-driven supply chain analytics solution designed to improve demand forecasting and inventory planning. Using historical retail sales data, the system predicts future demand and converts those predictions into actionable inventory recommendations such as safety stock, reorder points, and recommended inventory levels.

The solution is presented through an interactive dashboard built with Streamlit, allowing users to visualize historical sales trends, forecast future demand, and analyze inventory planning metrics.

Business Problem

Retail and supply chain organizations often face challenges such as:

Stockouts caused by inaccurate demand forecasts

Excess inventory leading to increased holding costs

Limited visibility into demand fluctuations

Traditional forecasting methods rely heavily on spreadsheets and manual analysis. This project demonstrates how AI-based demand forecasting and analytics can improve supply chain planning and support data-driven decision making.

Solution

The system follows a structured analytics workflow:

Data Cleaning & Preparation
Historical retail sales data is cleaned and transformed using Python and Pandas.

Demand Forecasting
A time-series forecasting model using Prophet predicts future weekly demand based on historical sales trends.

Inventory Optimization
Forecasted demand is used to calculate key supply chain metrics including safety stock, reorder point, and recommended inventory levels.

Interactive Dashboard
A Streamlit dashboard visualizes demand forecasts, historical trends, inventory recommendations, and supply chain risk indicators.

Key Features

Historical sales trend visualization

AI-based demand forecasting

Safety stock and reorder point calculations

Inventory planning recommendations

Demand risk indicators and stockout alerts

Interactive Streamlit dashboard

Downloadable inventory planning report

Technology Stack
Component	Technology
Data Processing	Python, Pandas
Forecasting Model	Prophet
Visualization	Matplotlib
Dashboard	Streamlit
Project Workflow
Raw Sales Data
      ↓
Data Cleaning
      ↓
Demand Forecasting Model
      ↓
Inventory Optimization
      ↓
Interactive Supply Chain Dashboard
Future Improvements

Potential extensions for this project include:

Multi-product demand forecasting

Supplier lead-time analysis

Transportation cost optimization

Real-time supply chain monitoring dashboards

Author

Sujith Vempati
Master’s in Engineering Management
Missouri University of Science and Technology

Interested in Supply Chain Analytics, Business Analytics, and Operations Analytics.
