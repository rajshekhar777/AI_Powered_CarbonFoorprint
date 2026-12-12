"""
AI-Powered Carbon Footprint Optimizer
======================================
Main entrypoint. All heavy logic lives in src/ modules.

Navigation:
  - CO2 Footprint Analysis  → src/views/dashboard.py  (carbon_footprint_app)
  - Real-Time Monitoring    → src/views/real_time.py   (real_time_monitoring_app)
  - AI Data Refinement      → src/views/refinement.py  (ai_data_refinement)
"""

import atexit
import streamlit as st
from streamlit_option_menu import option_menu

# ── Page configuration (must be first Streamlit call) ──────────────────────
st.set_page_config(
    page_title="AI-Powered Carbon Footprint Optimizer",
    page_icon="🏭",
    layout="wide"
)

# ── Global CSS ──────────────────────────────────────────────────────────────
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&display=swap');
    
    /* FORCE GLOBAL DARK MODE (DEEP NAVY BLUE / CYAN PALETTE) */
    .stApp, html, body, [data-testid="stAppViewContainer"] {
        background: radial-gradient(circle at 50% 50%, #0A1C36 0%, #030C1B 100%) !important;
        background-color: #030C1B !important;
        color: #F8FAFC !important;
        font-family: 'Outfit', sans-serif !important;
    }
    
    /* FORCE HEADERS AND TEXT TO LIGHT COLOR FOR READABILITY */
    h1, h2, h3, h4, h5, h6, p, span, label, .stMarkdown {
        color: #F8FAFC !important;
    }
    
    /* INPUT BOXES AND TEXT INPUTS */
    input, select, textarea, div[data-baseweb="input"] {
        background-color: #051124 !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(0, 180, 216, 0.4) !important;
        border-radius: 8px !important;
    }
    
    /* BASEWEB PORTAL AND DROPDOWN LISTBOX STYLING */
    div[data-baseweb="menu"], [role="listbox"], ul[role="listbox"], [data-baseweb="popover"], div[data-baseweb="select"] ul {
        background-color: #051124 !important;
        border: 1px solid rgba(0, 180, 216, 0.4) !important;
        color: #F8FAFC !important;
    }
    div[data-baseweb="menu"] *, [role="listbox"] *, ul[role="listbox"] *, [data-baseweb="popover"] *, div[data-baseweb="select"] ul * {
        color: #F8FAFC !important;
    }
    
    /* Option items specifically */
    li[role="option"], div[role="option"], [data-baseweb="select"] li {
        background-color: #051124 !important;
        color: #F8FAFC !important;
        padding: 8px 12px !important;
    }
    li[role="option"]:hover, div[role="option"]:hover, [data-baseweb="select"] li:hover {
        background-color: rgba(0, 180, 216, 0.25) !important;
        color: #00F5D4 !important;
    }
    li[role="option"][aria-selected="true"], div[role="option"][aria-selected="true"], [data-baseweb="select"] li[aria-selected="true"] {
        background-color: rgba(0, 180, 216, 0.35) !important;
        color: #F8FAFC !important;
    }

    /* SELECTBOX collapsed main styling */
    div[data-baseweb="select"] > div {
        background-color: #051124 !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(0, 180, 216, 0.4) !important;
        border-radius: 8px !important;
    }
    
    div[data-baseweb="select"] * {
        color: #F8FAFC !important;
    }
    
    /* STYLING FOR LABELS */
    div[data-testid="stWidgetLabel"] p {
        color: #94A3B8 !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }
    
    /* SIDEBAR GLASSMORPHISM */
    [data-testid="stSidebar"], [data-testid="stSidebar"]>div {
        background-color: #030C1B !important;
        background-image: none !important;
        border-right: 1px solid rgba(0, 180, 216, 0.25) !important;
    }
    [data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }
    
    /* PREMIUM GLOWING CONTAINER CARDS */
    .premium-card {
        background-color: rgba(5, 17, 36, 0.75) !important;
        border: 1px solid rgba(0, 180, 216, 0.35) !important;
        border-radius: 12px !important;
        padding: 20px !important;
        margin-bottom: 15px !important;
        box-shadow: 0 4px 20px 0 rgba(0, 0, 0, 0.5), 0 0 15px 0 rgba(0, 180, 216, 0.1) !important;
        backdrop-filter: blur(10px) !important;
        -webkit-backdrop-filter: blur(10px) !important;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1) !important;
    }
    .premium-card:hover {
        transform: translateY(-2px) !important;
        border-color: rgba(0, 245, 212, 0.6) !important;
        box-shadow: 0 8px 30px 0 rgba(0, 0, 0, 0.6), 0 0 20px 0 rgba(0, 245, 212, 0.2) !important;
    }
    
    /* TAB CONTAINER & NAVIGATION ELEMENTS */
    .stTabs [data-baseweb="tab-list"] {
        background-color: rgba(5, 17, 36, 0.5) !important;
        border-radius: 8px !important;
        padding: 4px !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    .stTabs [data-baseweb="tab"] {
        color: #94A3B8 !important;
        font-weight: 500 !important;
        padding: 10px 20px !important;
        border-radius: 6px !important;
        border: none !important;
        background-color: transparent !important;
        transition: all 0.2s ease !important;
    }
    .stTabs [data-baseweb="tab"]:hover {
        color: #00F5D4 !important;
        background-color: rgba(255, 255, 255, 0.02) !important;
    }
    .stTabs [aria-selected="true"] {
        color: #00F5D4 !important;
        background-color: rgba(0, 180, 216, 0.15) !important;
        font-weight: 600 !important;
    }
    
    /* PULSING STATUS INDICATORS */
    .status-badge {
        display: inline-flex;
        align-items: center;
        padding: 8px 16px;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 600;
        letter-spacing: 0.5px;
    }
    .status-connected {
        background-color: rgba(0, 245, 212, 0.15) !important;
        color: #00F5D4 !important;
        border: 1px solid rgba(0, 245, 212, 0.4) !important;
    }
    .status-disconnected {
        background-color: rgba(239, 68, 68, 0.15) !important;
        color: #EF4444 !important;
        border: 1px solid rgba(239, 68, 68, 0.4) !important;
    }
    .status-warning {
        background-color: rgba(245, 158, 11, 0.15) !important;
        color: #F59E0B !important;
        border: 1px solid rgba(245, 158, 11, 0.4) !important;
    }
    .pulse-dot {
        width: 8px;
        height: 8px;
        border-radius: 50%;
        margin-right: 10px;
        display: inline-block;
    }
    .status-connected .pulse-dot {
        background-color: #00F5D4 !important;
        animation: pulse-green 1.5s infinite;
    }
    .status-warning .pulse-dot {
        background-color: #F59E0B !important;
        animation: pulse-orange 1.5s infinite;
    }
    .status-disconnected .pulse-dot {
        background-color: #EF4444 !important;
        animation: pulse-red 1.5s infinite;
    }
    
    @keyframes pulse-green {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 245, 212, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 6px rgba(0, 245, 212, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 245, 212, 0); }
    }
    @keyframes pulse-orange {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(245, 158, 11, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 6px rgba(245, 158, 11, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(245, 158, 11, 0); }
    }
    @keyframes pulse-red {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 6px rgba(239, 68, 68, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(239, 68, 68, 0); }
    }

    /* CUSTOMIZED TREE SELECT CONTAINER */
    .stTreeSelect {
        background-color: rgba(5, 17, 36, 0.8) !important;
        border: 1px solid rgba(0, 180, 216, 0.3) !important;
        border-radius: 8px !important;
        padding: 15px !important;
        margin-bottom: 12px !important;
    }
    .node-container { padding-left: 12px !important; }
    .node-icon      { margin-right: 6px !important; }
    .node-class-object   { font-weight: 600 !important; color: #E2E8F0 !important; }
    .node-class-variable { color: #38BDF8 !important; }
    .node-class-method   { color: #F59E0B !important; font-style: italic !important; }
    
    /* STREAMLIT BUTTON STYLING OVERRIDES */
    .stButton>button {
        background-color: #051124 !important;
        border-radius: 8px !important;
        color: #F8FAFC !important;
        border: 1px solid rgba(0, 180, 216, 0.4) !important;
        transition: all 0.2s ease-in-out !important;
        font-weight: 600 !important;
        padding: 8px 16px !important;
    }
    .stButton>button:hover {
        border-color: #00F5D4 !important;
        background-color: rgba(0, 180, 216, 0.2) !important;
        box-shadow: 0 4px 12px rgba(0, 180, 216, 0.3) !important;
    }
    
    /* File uploader background override */
    div[data-testid="stFileUploader"], [data-testid="stFileUploader"] > section, [data-testid="stFileUploaderDropzone"] {
        background-color: rgba(5, 17, 36, 0.85) !important;
        border: 1px dashed rgba(0, 180, 216, 0.4) !important;
        border-radius: 8px !important;
    }
    div[data-testid="stFileUploader"] *, [data-testid="stFileUploader"] > section * {
        background-color: transparent !important;
        color: #F8FAFC !important;
    }

    /* Style Streamlit top header bar and remove default white space */
    [data-testid="stHeader"] {
        background: transparent !important;
        background-color: transparent !important;
        border-bottom: 1px solid rgba(0, 180, 216, 0.1) !important;
    }

    /* Selectbox dropdown elements */
    div[data-baseweb="select"] {
        background-color: #051124 !important;
        border: 1px solid rgba(0, 180, 216, 0.4) !important;
        border-radius: 8px !important;
    }
    div[data-baseweb="select"] * {
        color: #F8FAFC !important;
    }

    /* Dropdown list items styling */
    ul[role="listbox"] {
        background-color: #051124 !important;
        border: 1px solid rgba(0, 180, 216, 0.4) !important;
    }
    li[role="option"] {
        color: #F8FAFC !important;
    }
    li[role="option"]:hover {
        background-color: rgba(0, 180, 216, 0.2) !important;
    }

    /* REDUCE LARGE DEFAULT TOP PADDING ON MAIN CONTENT */
    [data-testid="stAppViewContainer"] > section.main > div.block-container {
        padding-top: 1rem !important;
    }
    
    /* STYLE SELECTBOX / DROPDOWN FOR SUB-NAVIGATION TO MATCH MAIN NAVIGATION */
    div[data-testid="stSelectbox"] > label {
        color: #94A3B8 !important;
        font-weight: bold !important;
        font-size: 0.95rem !important;
    }
    div[data-testid="stSelectbox"] div[data-baseweb="select"] {
        background-color: #051124 !important;
        border: 1px solid rgba(0, 130, 138, 0.3) !important;
        border-radius: 8px !important;
    }
    div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
        color: #F8FAFC !important; /* Makes the selected text white and readable */
        background-color: transparent !important;
    }
    /* Dropdown menu list styling */
    ul[role="listbox"] {
        background-color: #051124 !important;
        border: 1px solid rgba(0, 130, 138, 0.3) !important;
    }
    li[role="option"] {
        color: #E2E8F0 !important;
        background-color: #051124 !important;
    }
    li[role="option"]:hover {
        background-color: rgba(0, 130, 138, 0.2) !important;
        color: #F8FAFC !important;
    }
    }
    /* Hide the default h1 bottom margin added by Streamlit */
    [data-testid="stMarkdownContainer"] h1 {
        margin-top: 0 !important;
        padding-top: 0 !important;
    }
    
    /* STYLE DOWNLOAD BUTTONS TO REMOVE WHITE BACKGROUND */
    div.stDownloadButton > button {
        background-color: #051124 !important;
        color: #00828A !important;
        border: 1px solid rgba(0, 130, 138, 0.4) !important;
        border-radius: 8px !important;
        padding: 0.5rem 1rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    div.stDownloadButton > button:hover {
        background-color: rgba(0, 130, 138, 0.15) !important;
        border-color: #00828A !important;
        color: #F8FAFC !important;
        box-shadow: 0 0 10px rgba(0, 130, 138, 0.2) !important;
    }
    div.stDownloadButton > button:active {
        background-color: rgba(0, 130, 138, 0.3) !important;
    }
    
    /* Fix Streamlit chat input bottom container white background */
    [data-testid="stBottom"], [data-testid="stBottom"] > div {
        background-color: transparent !important;
        background: transparent !important;
        border: none !important;
    }
    [data-testid="stChatInput"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 12px !important;
    }
    [data-testid="stChatInput"] textarea {
        background-color: transparent !important;
        color: #000000 !important;
        border: none !important;
    }
    </style>
    """, unsafe_allow_html=True)


# ── Lazy imports (avoid import errors before page config) ───────────────────
from src.views.real_time  import real_time_monitoring_app
from src.views.refinement import ai_data_refinement
from src.views.mcp_client_view import mcp_client_view

# ── carbon_footprint_app is kept inline here because it wires together ──────
# ── several sub-pages via its own sidebar selectbox. ────────────────────────
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import uuid
from datetime import datetime, timedelta
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split

from config.settings             import AZURE_API_KEY, AZURE_API_BASE, AZURE_DEPLOYMENT
from src.core.emissions          import calculate_co2_emissions, calculate_total_emissions
from src.core.optimization       import calculate_base_metrics
from src.views.dashboard         import (
    create_co2_dashboard_with_ai,
    display_ai_recommendations,
    AI_Production_Analysis,
)
from src.views.genai_opt         import GenAI_based_Optimization
from src.views.chat              import run_chat_assistant


# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────

def cleanup():
    """Disconnect OPC UA client and MCP client on session end."""
    if hasattr(st.session_state, 'opc_client') and st.session_state.opc_client:
        st.session_state.opc_client.disconnect()
    if hasattr(st.session_state, 'mcp_conn') and st.session_state.mcp_conn:
        st.session_state.mcp_conn.disconnect()

atexit.register(cleanup)


def load_data(uploaded_file):
    """Load and validate an uploaded manufacturing data file."""
    if uploaded_file is None:
        return None

    try:
        if uploaded_file.name.endswith('.csv'):
            data = pd.read_csv(uploaded_file)
        else:
            data = pd.read_excel(uploaded_file)

        required_columns = [
            'Timestamp', 'Machine_Energy', 'Production_Volume',
            'Raw_Material_Usage', 'Waste_Generated', 'Water_Consumption',
            'Production_Hours', 'Temperature', 'Maintenance_Hours',
            'Fuel_Consumption', 'Gas_Consumption'
        ]

        missing_columns = [col for col in required_columns if col not in data.columns]
        if missing_columns:
            st.error(f"Missing required columns: {', '.join(missing_columns)}")
            return None

        data['Timestamp'] = pd.to_datetime(data['Timestamp'])

        numeric_columns = [
            'Machine_Energy', 'Production_Volume', 'Raw_Material_Usage',
            'Waste_Generated', 'Water_Consumption', 'Production_Hours',
            'Temperature', 'Maintenance_Hours', 'Fuel_Consumption', 'Gas_Consumption'
        ]

        for col in numeric_columns:
            try:
                data[col] = pd.to_numeric(data[col], errors='coerce')
            except Exception as e:
                st.error(f"Error converting {col} to numeric values: {str(e)}")
                return None

        for col in numeric_columns:
            if (data[col] < 0).any():
                st.warning(f"Negative values found in {col}. Please verify your data.")

        if 'CO2_Emissions' not in data.columns:
            data['CO2_Emissions'], emissions_breakdown = calculate_co2_emissions(data)
            st.session_state['emissions_breakdown'] = emissions_breakdown
            st.session_state['has_calculated_emissions'] = True

        st.session_state['data_summary'] = {
            'total_records': len(data),
            'date_range': f"{data['Timestamp'].min()} to {data['Timestamp'].max()}",
            'missing_values': data[numeric_columns].isnull().sum().to_dict()
        }

        return data

    except Exception as e:
        st.error(f"Error loading file: {str(e)}")
        return None


# ─────────────────────────────────────────────────────────────────────────────
# CO2 Analysis Page (with sub-menu)
# ─────────────────────────────────────────────────────────────────────────────

def carbon_footprint_app():
    """Full CO2 Footprint Analysis page with file upload and sub-module navigation."""
    st.sidebar.header("Data Upload")
    uploaded_file = st.sidebar.file_uploader(
        "Upload your manufacturing data (CSV or Excel)",
        type=['csv', 'xlsx', 'xls']
    )

    st.sidebar.header("AI Analysis")
    submenu = st.sidebar.selectbox(
        "Select Module",
        [
            "CO2 Emission Analysis",
            "AI Recommendations & Insights",
            "AI Production Analysis",
            "AI Predictions",
            "AI Optimization",
            "Reports",
            "AI Chat Assistant"
        ]
    )

    data = load_data(uploaded_file)
    if data is not None:
        st.session_state['uploaded_data'] = data
    else:
        # Fallback to previously loaded data if the user switched tabs
        data = st.session_state.get('uploaded_data')

    if data is None:
        st.warning("Please upload your data file to begin analysis.")
        st.info("Required columns in the data file:")
        st.write("""
            - Timestamp
            - Machine_Energy
            - Production_Volume
            - Raw_Material_Usage
            - Waste_Generated
            - Water_Consumption
            - Production_Hours
            - Temperature
            - Maintenance_Hours
            - Fuel_Consumption
            - Gas_Consumption
        """)
        return

    match submenu:
        case "CO2 Emission Analysis" if 'has_calculated_emissions' in st.session_state:
            create_co2_dashboard_with_ai(
                data=data,
                emissions_data=st.session_state['emissions_breakdown']
            )

        case "AI Recommendations & Insights":
            display_ai_recommendations(
                data=data,
                emissions_data=st.session_state.get('emissions_breakdown', {}),
                azure_endpoint=AZURE_API_BASE,
                azure_api_key=AZURE_API_KEY
            )

        case "AI Production Analysis":
            AI_Production_Analysis(data)

        case "AI Predictions":
            st.header("AI-Powered Emissions Prediction")
            try:
                features = [
                    'Machine_Energy', 'Production_Volume', 'Raw_Material_Usage',
                    'Water_Consumption', 'Production_Hours', 'Temperature'
                ]
                X = data[features]
                y = data['CO2_Emissions']

                X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
                scaler = StandardScaler()
                X_train_scaled = scaler.fit_transform(X_train)

                model = RandomForestRegressor(n_estimators=100, random_state=42)
                model.fit(X_train_scaled, y_train)

                X_scaled = scaler.transform(X)
                predictions = model.predict(X_scaled)
                data['Predicted_CO2_Emissions'] = predictions
                data['Prediction_Error'] = data['CO2_Emissions'] - data['Predicted_CO2_Emissions']
                data['Error_Percentage'] = (data['Prediction_Error'] / data['CO2_Emissions']) * 100

                st.subheader("Model Performance Metrics")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Average Prediction Error", f"{abs(data['Prediction_Error']).mean():.2f} kg")
                with col2:
                    st.metric("Model Accuracy", f"{100 - abs(data['Error_Percentage']).mean():.2f}%")
                with col3:
                    st.metric("R² Score", f"{model.score(X_scaled, y):.3f}")

                viz_tab1, viz_tab2 = st.tabs(["Predictions Analysis", "Feature Importance"])

                with viz_tab1:
                    fig1 = px.line(
                        data, x='Timestamp',
                        y=['CO2_Emissions', 'Predicted_CO2_Emissions'],
                        title='Actual vs Predicted CO2 Emissions Over Time',
                        color_discrete_map={
                            'CO2_Emissions': 'blue',
                            'Predicted_CO2_Emissions': 'red'
                        }
                    )
                    st.plotly_chart(fig1, use_container_width=True)

                    fig2 = px.scatter(
                        data, x='CO2_Emissions', y='Predicted_CO2_Emissions',
                        title='Predicted vs Actual Emissions'
                    )
                    st.plotly_chart(fig2, use_container_width=True)

                with viz_tab2:
                    importance_df = pd.DataFrame({
                        'Feature': features,
                        'Importance': model.feature_importances_
                    }).sort_values('Importance', ascending=False)

                    fig3 = px.bar(importance_df, x='Feature', y='Importance',
                                  title='Feature Importance in CO2 Emissions Prediction')
                    st.plotly_chart(fig3, use_container_width=True)

                    corr = data[features + ['CO2_Emissions']].corr()['CO2_Emissions'].sort_values(ascending=False)
                    st.write("Feature Correlations with CO2 Emissions:")
                    st.dataframe(corr.round(3))

                st.subheader("Emission Predictor")
                p1, p2, p3 = st.columns(3)
                with p1:
                    energy = st.number_input("Machine Energy (kWh)", value=float(data['Machine_Energy'].mean()))
                    production = st.number_input("Production Volume (units)", value=float(data['Production_Volume'].mean()))
                with p2:
                    material = st.number_input("Raw Material Usage (kg)", value=float(data['Raw_Material_Usage'].mean()))
                    water = st.number_input("Water Consumption (L)", value=float(data['Water_Consumption'].mean()))
                with p3:
                    hours = st.number_input("Production Hours", value=float(data['Production_Hours'].mean()))
                    temp = st.number_input("Temperature (°C)", value=float(data['Temperature'].mean()))

                if st.button("Predict Emissions"):
                    input_data = np.array([[energy, production, material, water, hours, temp]])
                    input_scaled = scaler.transform(input_data)
                    prediction = model.predict(input_scaled)[0]
                    avg_emissions = data['CO2_Emissions'].mean()
                    diff_pct = ((prediction - avg_emissions) / avg_emissions) * 100

                    st.success(f"Predicted CO2 Emissions: {prediction:.2f} kg")
                    if prediction > avg_emissions:
                        st.warning(f"⚠️ This is {abs(diff_pct):.1f}% higher than average emissions")
                    else:
                        st.info(f"✅ This is {abs(diff_pct):.1f}% lower than average emissions")

            except Exception as e:
                st.error(f"An error occurred in the prediction process: {str(e)}")

        case "AI Optimization":
            GenAI_based_Optimization(data)

        case "Reports":
            st.header("Environmental Impact Reports")
            report_period = st.selectbox("Select Report Period", ["Monthly", "Quarterly", "Yearly", "Custom"])

            if report_period == "Custom":
                col1, col2 = st.columns(2)
                with col1:
                    start_date = st.date_input("Start Date", min(data['Timestamp']))
                with col2:
                    end_date = st.date_input("End Date", max(data['Timestamp']))
                data_filtered = data[
                    (data['Timestamp'].dt.date >= start_date) &
                    (data['Timestamp'].dt.date <= end_date)
                ]
            else:
                data_filtered = data

            total_kg, total_tonnes = calculate_total_emissions(data_filtered)

            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("Total CO2 Emissions", f"{total_tonnes:.2f} tonnes")
            with col2:
                avg_efficiency = data_filtered['Production_Volume'].sum() / data_filtered['Machine_Energy'].sum()
                st.metric("Energy Efficiency", f"{avg_efficiency:.2f} units/kWh")
            with col3:
                waste_ratio = data_filtered['Waste_Generated'].sum() / data_filtered['Raw_Material_Usage'].sum() * 100
                st.metric("Waste Ratio", f"{waste_ratio:.1f}%")
            with col4:
                carbon_intensity = total_kg / data_filtered['Production_Volume'].sum()
                st.metric("Carbon Intensity", f"{carbon_intensity:.2f} kg/unit")

            col1, col2 = st.columns(2)
            with col1:
                st.download_button(
                    label="Download Raw Data",
                    data=data_filtered.to_csv(index=False),
                    file_name=f"raw_data_{pd.Timestamp.now().strftime('%Y%m%d')}.csv",
                    mime="text/csv"
                )

        case "AI Chat Assistant":
            run_chat_assistant()


# ─────────────────────────────────────────────────────────────────────────────
# Main Navigation
# ─────────────────────────────────────────────────────────────────────────────

def main():
    # ── Initialise OPC UA session state defaults (needed for sidebar panel) ──
    _opc_defaults = {
        'connection_status': "Not Connected",
        'opc_client': None,
        'monitored_nodes': {},
        'historical_data': [],
        'tree_data': [],
        'monitoring_paused': False,
        'last_save_time': 0,
        'checked_nodes': []
    }
    for _k, _v in _opc_defaults.items():
        if _k not in st.session_state:
            st.session_state[_k] = _v

    with st.sidebar:
        selected = option_menu(
            menu_title="Navigation",
            options=[
                "CO2 Footprint Analysis",
                "Real-Time Monitoring",
                "AI Data Refinement",
                "MCP Client"
            ],
            icons=["bar-chart-line", "activity", "cpu", "link"],
            menu_icon="cast",
            default_index=0,
            styles={
                "container": {
                    "padding": "6px !important",
                    "background-color": "#0F172A !important",
                    "border": "1px solid rgba(0, 130, 138, 0.25) !important",
                    "border-radius": "10px !important"
                },
                "icon": {"color": "#00828A !important", "font-size": "18px"},
                "nav-link": {
                    "font-size": "14px",
                    "text-align": "left",
                    "margin": "4px 0px",
                    "--hover-color": "rgba(0, 130, 138, 0.15) !important",
                    "color": "#F8FAFC !important",
                    "font-family": "'Outfit', sans-serif !important"
                },
                "nav-link-selected": {
                    "background-color": "rgba(0, 130, 138, 0.25) !important",
                    "color": "#F8FAFC !important",
                    "font-weight": "600 !important",
                    "border-left": "3px solid #00828A"
                },
                "menu-title": {
                    "color": "#94A3B8 !important",
                    "font-weight": "bold !important",
                    "font-family": "'Outfit', sans-serif !important"
                }
            }
        )

        # ── OPC UA Server Connection Panel (only for Real-Time Monitoring) ──
        if selected == "Real-Time Monitoring":
            st.markdown("""
                <div style='margin-top: 20px; padding: 14px; background: rgba(0,130,138,0.08);
                            border: 1px solid rgba(0,130,138,0.3); border-radius: 10px;'>
                    <div style='display:flex; align-items:center; gap:8px; margin-bottom:10px;'>
                        <span style='font-size:1.1rem;'>&#128268;</span>
                        <span style='color:#00828A; font-weight:700; font-size:0.95rem;'>OPC UA Server</span>
                    </div>
                </div>
            """, unsafe_allow_html=True)

            server_url_sidebar = st.text_input(
                "Server URL",
                value=st.session_state.get('opc_server_url', 'opc.tcp://localhost:48010'),
                key="opc_server_url_input",
                label_visibility="collapsed",
                placeholder="opc.tcp://localhost:48010"
            )
            st.session_state['opc_server_url'] = server_url_sidebar

            _sb_c1, _sb_c2 = st.columns(2)
            _connect_clicked    = _sb_c1.button("Connect",    key="sidebar_connect",    use_container_width=True)
            _disconnect_clicked = _sb_c2.button("Disconnect", key="sidebar_disconnect", use_container_width=True)

            # Handle connect / disconnect directly here
            if _connect_clicked:
                try:
                    from src.integration.opcua import OPCUA_Client
                    from src.views.real_time import _build_tree_structure
                    st.session_state.opc_client = OPCUA_Client(server_url_sidebar, st)
                    if st.session_state.opc_client.client:
                        st.session_state.connection_status = "Connected"
                        st.session_state.tree_data = _build_tree_structure(st.session_state.opc_client)
                        st.rerun()
                    else:
                        st.session_state.connection_status = "Connection Failed"
                except Exception as _e:
                    st.error(f"Connection Error: {str(_e)}")
                    st.session_state.connection_status = "Connection Error"

            if _disconnect_clicked:
                try:
                    if st.session_state.opc_client:
                        st.session_state.opc_client.disconnect()
                    st.session_state.opc_client = None
                    st.session_state.connection_status = "Disconnected"
                    st.session_state.monitored_nodes = {}
                    st.session_state.tree_data = []
                    st.session_state.checked_nodes = []
                    st.rerun()
                except Exception as _e:
                    st.error(f"Disconnection Error: {str(_e)}")

            # Connection status badge
            _status = st.session_state.connection_status
            if _status == "Connected":
                _sc = "status-connected"
            elif _status in ["Connecting...", "Disconnected", "Not Connected"]:
                _sc = "status-warning"
            else:
                _sc = "status-disconnected"

            st.markdown(f"""
                <div style='text-align:center; margin-top:10px; padding:10px;
                            background:rgba(5,17,36,0.6); border-radius:8px;
                            border:1px solid rgba(0,130,138,0.2);'>
                    <div style='font-size:0.75rem; color:#888; margin-bottom:6px; letter-spacing:1px;'>CONNECTION STATUS</div>
                    <div class='status-badge {_sc}'>
                        <span class='pulse-dot'></span>
                        {_status}
                    </div>
                </div>
            """, unsafe_allow_html=True)

            # Monitoring controls (only shown when connected)
            if _status == "Connected":
                st.markdown("<div style='margin-top:14px; color:#94A3B8; font-size:0.85rem; font-weight:600;'>MONITORING</div>", unsafe_allow_html=True)
                st.markdown(f"<div style='color:#E2E8F0; font-size:0.9rem; margin-bottom:8px;'>Active nodes: <b>{len(st.session_state.monitored_nodes)}</b></div>", unsafe_allow_html=True)
                _mc1, _mc2 = st.columns(2)
                with _mc1:
                    if st.button("Pause", key="sidebar_pause", use_container_width=True):
                        st.session_state.monitoring_paused = True
                with _mc2:
                    if st.button("Resume", key="sidebar_resume", use_container_width=True):
                        st.session_state.monitoring_paused = False
                if st.session_state.monitoring_paused:
                    st.caption("Monitoring paused.")

    if selected != "Real-Time Monitoring":
        st.markdown("""
            <div style='padding: 8px 0 4px 0; margin-bottom: 4px;'>
                <span style='font-size: 1.35rem; font-weight: 700; color: #E2E8F0; letter-spacing: -0.3px;'>
                    AI-Powered Carbon Footprint Optimizer
                </span>
            </div>
        """, unsafe_allow_html=True)

    if selected == "CO2 Footprint Analysis":
        carbon_footprint_app()
    elif selected == "Real-Time Monitoring":
        real_time_monitoring_app()
    elif selected == "AI Data Refinement":
        ai_data_refinement()
    elif selected == "MCP Client":
        mcp_client_view()


if __name__ == "__main__":
    main()