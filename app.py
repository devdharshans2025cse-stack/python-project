# app.py
# This is the main application file using Streamlit.

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from calculator import calculate_estimated_fuel

# --- Page Configuration ---
st.set_page_config(page_title="Ship Fuel Analytics", page_icon="🚢", layout="wide")

st.title("🚢 Ship Fuel Consumption and Analytic System")
st.markdown("Welcome to the beginner-friendly maritime analytics dashboard. Use the sidebar to calculate expected fuel, or view historical analytics below.")

# --- Sidebar: Fuel Calculator ---
st.sidebar.header("Fuel Estimator Calculator")
st.sidebar.markdown("Calculate expected fuel for a new voyage.")

# Get user input from the sidebar
input_distance = st.sidebar.number_input("Distance (km)", min_value=1.0, value=1000.0, step=100.0)
input_speed = st.sidebar.slider("Speed (knots)", min_value=5, max_value=30, value=15)
input_type = st.sidebar.selectbox("Ship Type", ["Cargo", "Tanker", "Passenger"])

if st.sidebar.button("Calculate Fuel"):
    # Calculate fuel using our calculator logic
    estimated_fuel = calculate_estimated_fuel(input_distance, input_speed, input_type)
    st.sidebar.success(f"**Estimated Fuel:** {estimated_fuel} tons")

# --- Main Page: Analytics Dashboard ---
st.header("📊 Historical Voyage Analytics")

# Load sample data
data_file = os.path.join("data", "sample_voyages.csv")
if os.path.exists(data_file):
    df = pd.read_csv(data_file)
    
    # Show summary metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Voyages Recorded", len(df))
    col2.metric("Total Distance (km)", f"{df['Distance_km'].sum():,.0f}")
    col3.metric("Total Fuel Consumed (tons)", f"{df['Fuel_Consumed_tons'].sum():,.0f}")
    
    # Analytics Filters
    st.subheader("Chart Filters")
    # Multiselect for ship type
    all_ship_types = df['Ship_Type'].unique()
    selected_ship_types = st.multiselect(
        "Select Ship Types to Display",
        options=all_ship_types,
        default=all_ship_types
    )
    
    # Filter the dataframe
    filtered_df = df[df['Ship_Type'].isin(selected_ship_types)]
    
    # Analytics Charts
    st.subheader("Fuel Consumption Analysis")
    
    if filtered_df.empty:
        st.info("No data available for the selected filters.")
    else:
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            st.markdown("**Average Fuel Consumption by Ship Type**")
            # Group by ship type and calculate average fuel
            avg_fuel_by_type = filtered_df.groupby("Ship_Type")["Fuel_Consumed_tons"].mean()
            
            # Plot using Matplotlib
            fig1, ax1 = plt.subplots(figsize=(6, 4))
            avg_fuel_by_type.plot(kind='bar', ax=ax1, color=['#4C72B0', '#55A868', '#C44E52'])
            ax1.set_ylabel("Avg Fuel (tons)")
            ax1.set_xlabel("Ship Type")
            st.pyplot(fig1)
            
        with col_chart2:
            st.markdown("**Distance vs Fuel Consumed**")
            fig2, ax2 = plt.subplots(figsize=(6, 4))
            
            # Color code by ship type
            colors = {'Cargo': '#4C72B0', 'Tanker': '#55A868', 'Passenger': '#C44E52'}
            for ship_type, color in colors.items():
                subset = filtered_df[filtered_df['Ship_Type'] == ship_type]
                if not subset.empty:
                    ax2.scatter(subset['Distance_km'], subset['Fuel_Consumed_tons'], c=color, label=ship_type, alpha=0.7)
                
            ax2.set_xlabel("Distance (km)")
            ax2.set_ylabel("Fuel Consumed (tons)")
            ax2.legend(title="Ship Type")
            st.pyplot(fig2)
            
        st.markdown("---")
        st.markdown("**Speed vs Fuel Consumed**")
        fig3, ax3 = plt.subplots(figsize=(10, 4))
        
        for ship_type, color in colors.items():
            subset = filtered_df[filtered_df['Ship_Type'] == ship_type]
            if not subset.empty:
                # s=100 makes the points slightly larger
                ax3.scatter(subset['Speed_knots'], subset['Fuel_Consumed_tons'], c=color, label=ship_type, alpha=0.7, s=100)
            
        ax3.set_xlabel("Speed (knots)")
        ax3.set_ylabel("Fuel Consumed (tons)")
        ax3.legend(title="Ship Type")
        ax3.grid(True, linestyle='--', alpha=0.6)
        st.pyplot(fig3)
else:
    st.warning("Sample data file not found. Please ensure 'data/sample_voyages.csv' exists.")
