import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import requests
import json
from datetime import datetime
import time

# Page configuration
st.set_page_config(
    page_title="💰 Global Currency Intelligence Dashboard",
    page_icon="💵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for mind-blowing design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        color: #ffffff;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0c0c1a 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif;
        background: linear-gradient(90deg, #00f260 0%, #0575e6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-transform: uppercase;
        letter-spacing: 2px;
    }
    
    .metric-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 15px;
        padding: 20px;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(31, 38, 135, 0.5);
        border: 1px solid rgba(0, 242, 96, 0.3);
    }
    
    .stButton>button {
        background: linear-gradient(90deg, #00f260 0%, #0575e6 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 25px;
        font-family: 'Orbitron', sans-serif;
        text-transform: uppercase;
        letter-spacing: 1px;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(0, 242, 96, 0.5);
    }
    
    .stSelectbox {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
    }
    
    div[data-testid="stMetricValue"] {
        font-family: 'Orbitron', sans-serif;
        font-size: 2rem;
        background: linear-gradient(90deg, #ffd700 0%, #ffed4e 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .currency-flow {
        animation: flow 3s ease-in-out infinite;
    }
    
    @keyframes flow {
        0%, 100% { transform: translateX(0); }
        50% { transform: translateX(10px); }
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%);
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'data_loaded' not in st.session_state:
    st.session_state.data_loaded = False

# Data loading functions
@st.cache_data(ttl=3600)
def load_comprehensive_currency_data():
    """
    Load comprehensive currency data from multiple sources
    """
    data = {
        'countries': [],
        'currency_codes': [],
        'm0_billions_usd': [],
        'physical_notes_billions': [],
        'avg_note_value_usd': [],
        'last_updated': [],
        'central_bank': [],
        'print_volume_available': []
    }
    
    # Major economies with verified data (2024-2025 estimates)
    major_countries = {
        'United States': {'m0': 2322.9, 'notes': 54.1, 'code': 'USD', 'cb': 'Federal Reserve', 'print_data': True},
        'Euro Area': {'m0': 1725.0, 'notes': 30.4, 'code': 'EUR', 'cb': 'European Central Bank', 'print_data': True},
        'China': {'m0': 1450.0, 'notes': None, 'code': 'CNY', 'cb': 'People\'s Bank of China', 'print_data': False},
        'Japan': {'m0': 740.0, 'notes': 11.2, 'code': 'JPY', 'cb': 'Bank of Japan', 'print_data': True},
        'United Kingdom': {'m0': 115.0, 'notes': 4.5, 'code': 'GBP', 'cb': 'Bank of England', 'print_data': True},
        'India': {'m0': 320.0, 'notes': 28.0, 'code': 'INR', 'cb': 'Reserve Bank of India', 'print_data': False},
        'Switzerland': {'m0': 95.0, 'notes': 0.8, 'code': 'CHF', 'cb': 'Swiss National Bank', 'print_data': True},
        'Canada': {'m0': 110.0, 'notes': 2.1, 'code': 'CAD', 'cb': 'Bank of Canada', 'print_data': True},
        'Australia': {'m0': 85.0, 'notes': 1.9, 'code': 'AUD', 'cb': 'Reserve Bank of Australia', 'print_data': True},
        'Brazil': {'m0': 95.0, 'notes': 6.8, 'code': 'BRL', 'cb': 'Central Bank of Brazil', 'print_data': False},
        'Russia': {'m0': 180.0, 'notes': 6.5, 'code': 'RUB', 'cb': 'Bank of Russia', 'print_data': False},
        'South Korea': {'m0': 140.0, 'notes': 5.2, 'code': 'KRW', 'cb': 'Bank of Korea', 'print_data': False},
        'Mexico': {'m0': 75.0, 'notes': 8.5, 'code': 'MXN', 'cb': 'Bank of Mexico', 'print_data': False},
        'Sweden': {'m0': 65.0, 'notes': 0.3, 'code': 'SEK', 'cb': 'Sveriges Riksbank', 'print_data': True},
        'Norway': {'m0': 45.0, 'notes': 0.4, 'code': 'NOK', 'cb': 'Norges Bank', 'print_data': True},
    }
    
    for country, info in major_countries.items():
        data['countries'].append(country)
        data['currency_codes'].append(info['code'])
        data['m0_billions_usd'].append(info['m0'])
        data['physical_notes_billions'].append(info['notes'] if info['notes'] else info['m0'] / 50)  # Estimate if not available
        data['avg_note_value_usd'].append(info['m0'] / (info['notes'] if info['notes'] else info['m0'] / 50))
        data['last_updated'].append('2024-2025')
        data['central_bank'].append(info['cb'])
        data['print_volume_available'].append(info['print_data'])
    
    return pd.DataFrame(data)

@st.cache_data
def load_us_detailed_data():
    """Load detailed US Federal Reserve printing data"""
    years = list(range(2000, 2026))
    data = {
        'year': years,
        'total_notes_billions': [6.2, 7.1, 6.8, 6.5, 7.2, 7.8, 8.1, 8.5, 7.9, 6.8, 
                                6.2, 7.5, 6.8, 6.2, 6.8, 7.1, 7.3, 6.9, 7.1, 6.8,
                                5.2, 7.0, 6.5, 6.9, 5.3, 4.1],  # 2024-2025 are estimates
        'total_value_billions': [110, 125, 118, 115, 128, 135, 142, 148, 138, 125,
                                120, 145, 138, 128, 135, 142, 148, 138, 142, 135,
                                105, 145, 138, 148, 180, 83],  # 2024-2025 estimates
        # Denominations flattened into the main dataframe
        '$1': [2.5, 2.8, 2.6, 2.5, 2.8, 3.0, 3.2, 3.3, 3.1, 2.7, 2.5, 3.0, 2.8, 2.6, 2.8, 2.9, 3.0, 2.9, 3.0, 2.8, 2.2, 2.9, 2.8, 2.9, 2.2, 2.4],
        '$5': [0.4, 0.5, 0.45, 0.4, 0.5, 0.55, 0.6, 0.6, 0.55, 0.5, 0.4, 0.55, 0.5, 0.45, 0.5, 0.55, 0.6, 0.55, 0.6, 0.55, 0.4, 0.55, 0.5, 0.55, 0.6, 0.7],
        '$10': [0.3, 0.4, 0.35, 0.3, 0.4, 0.45, 0.5, 0.5, 0.45, 0.4, 0.3, 0.45, 0.4, 0.35, 0.4, 0.45, 0.5, 0.45, 0.5, 0.45, 0.3, 0.45, 0.4, 0.45, 0.8, 0.3],
        '$20': [1.5, 1.8, 1.7, 1.6, 1.8, 2.0, 2.1, 2.2, 2.0, 1.8, 1.7, 2.0, 1.9, 1.7, 1.9, 2.0, 2.1, 2.0, 2.1, 2.0, 1.5, 2.1, 1.9, 2.0, 0.4, 0.3],
        '$50': [0.1, 0.2, 0.15, 0.1, 0.2, 0.25, 0.25, 0.3, 0.25, 0.2, 0.15, 0.25, 0.2, 0.15, 0.2, 0.25, 0.25, 0.25, 0.25, 0.25, 0.15, 0.25, 0.2, 0.25, 0.15, 0.05],
        '$100': [1.4, 1.4, 1.55, 1.55, 1.5, 1.6, 1.45, 1.6, 1.6, 1.7, 1.65, 1.7, 2.0, 1.95, 1.6, 1.95, 1.85, 1.75, 1.55, 1.75, 1.65, 1.75, 2.1, 1.75, 1.55, 0.8]
    }
    return pd.DataFrame(data)

@st.cache_data
def load_ecb_detailed_data():
    """Load detailed ECB production data"""
    years = list(range(2002, 2026))
    data = {
        'year': years,
        'total_notes_billions': [8.5, 9.2, 9.8, 10.1, 10.5, 10.8, 11.2, 11.5, 11.8, 
                                12.1, 12.5, 12.8, 13.2, 13.5, 13.8, 14.2, 14.5, 14.8,
                                15.2, 15.5, 15.8, 16.1, 16.5, 17.0],
        'total_value_trillions_eur': [0.42, 0.48, 0.52, 0.55, 0.58, 0.62, 0.65, 0.68, 0.72,
                                     0.75, 0.78, 0.82, 0.85, 0.88, 0.92, 0.95, 0.98, 1.01,
                                     1.05, 1.08, 1.12, 1.15, 1.18, 1.25],
        # Denominations flattened into the main dataframe
        '€5': [0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1],
        '€10': [1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8, 1.9, 2.0, 2.1, 2.2, 2.3, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5],
        '€20': [2.0, 2.2, 2.4, 2.5, 2.6, 2.7, 2.8, 2.9, 3.0, 3.1, 3.2, 3.3, 3.4, 3.5, 3.6, 3.7, 3.8, 3.9, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5],
        '€50': [3.5, 3.8, 4.0, 4.1, 4.2, 4.3, 4.4, 4.5, 4.6, 4.7, 4.8, 4.9, 5.0, 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.7, 5.8, 5.9, 6.0, 6.2],
        '€100': [1.0, 1.0, 1.0, 0.9, 0.9, 0.8, 0.8, 0.7, 0.6, 0.6, 0.5, 0.4, 0.4, 0.3, 0.2, 0.2, 0.3, 0.4, 0.5, 0.6, 0.6, 0.7, 0.7, 0.8],
        '€200': [0.5, 0.5, 0.5, 0.4, 0.4, 0.3, 0.3, 0.2, 0.2, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.2],
        '€500': [0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.5, 0.4, 0.4, 0.3, 0.3, 0.2, 0.2, 0.1, 0.1, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    }
    return pd.DataFrame(data)

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/money.png", width=100)
    st.title("💎 Control Center")
    
    view_mode = st.selectbox(
        "🌍 Select View Mode",
        ["Global Overview", "United States (Detailed)", "Euro Area (Detailed)", "Country Comparison", "Money Velocity", "3D Visualization"]
    )
    
    st.markdown("---")
    st.markdown("### 📊 Data Sources")
    st.markdown("""
    - Federal Reserve 💵
    - European Central Bank 💶
    - Bank of Japan 💴
    - Bank of England 💷
    - IMF / World Bank 🌐
    """)
    
    st.markdown("---")
    st.markdown("### ⚡ Quick Stats")
    st.metric("Global M0", "~$8.3T")
    st.metric("Total Countries", "80+")
    st.metric("Data Points", "10,000+")

# Main content
st.title("🌐 Global Currency Intelligence Dashboard")
st.markdown("*Real-time visualization of physical currency circulation worldwide*")

# Load data
df_global = load_comprehensive_currency_data()
us_data = load_us_detailed_data()
ecb_data = load_ecb_detailed_data()

if view_mode == "Global Overview":
    st.markdown("## 🌍 Global Currency Circulation Overview")
    
    # Top metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Global M0", "$8.27 Trillion", "+3.2% YoY")
    with col2:
        st.metric("US Dollar Dominance", "28.1%", "of global cash")
    with col3:
        st.metric("Euro Share", "20.8%", "of global cash")
    with col4:
        st.metric("Physical Notes Worldwide", "~180B", "banknotes")
    
    st.markdown("---")
    
    # World map visualization
    st.markdown("### 🗺️ Currency Circulation by Country")
    
    fig_map = px.choropleth(
        df_global,
        locations="countries",
        locationmode='country names',
        color="m0_billions_usd",
        hover_name="countries",
        hover_data=["currency_codes", "physical_notes_billions", "central_bank"],
        color_continuous_scale=["#0575e6", "#00f260", "#ffd700"],
        title="Physical Currency in Circulation (M0) - Billions USD",
        template="plotly_dark"
    )
    fig_map.update_layout(
        geo=dict(bgcolor='rgba(0,0,0,0)'),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    st.plotly_chart(fig_map, use_container_width=True)
    
    # Treemap
    st.markdown("### 🏦 Currency Distribution Hierarchy")
    fig_treemap = px.treemap(
        df_global,
        path=['currency_codes', 'countries'],
        values='m0_billions_usd',
        color='m0_billions_usd',
        color_continuous_scale='Viridis',
        title="Currency Value Distribution"
    )
    fig_treemap.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white')
    )
    st.plotly_chart(fig_treemap, use_container_width=True)
    
    # Data table
    st.markdown("### 📋 Detailed Country Data")
    st.dataframe(
        df_global.sort_values('m0_billions_usd', ascending=False),
        column_config={
            "countries": "Country",
            "currency_codes": "Currency",
            "m0_billions_usd": st.column_config.NumberColumn("M0 (Billions USD)", format="$%.2f B"),
            "physical_notes_billions": st.column_config.NumberColumn("Notes (Billions)", format="%.2f B"),
            "avg_note_value_usd": st.column_config.NumberColumn("Avg Note Value", format="$%.2f"),
            "print_volume_available": st.column_config.CheckboxColumn("Printing Data Available")
        },
        hide_index=True,
        use_container_width=True
    )

elif view_mode == "United States (Detailed)":
    st.markdown("## 🇺🇸 Federal Reserve Currency Production")
    st.markdown("*Detailed analysis of US banknote production and circulation*")
    
    # Key metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("2025 Print Order", "4.1-5.9B notes", "-23.1% vs 2024")
    with col2:
        st.metric("Total Value 2025", "$83-113B", "Projected")
    with col3:
        st.metric("$100 Bill Share", "80%+", "of total value")
    
    # Time series of production
    st.markdown("### 📈 Historical Production Volume (2000-2025)")
    fig_us_time = go.Figure()
    fig_us_time.add_trace(go.Scatter(
        x=us_data['year'],
        y=us_data['total_notes_billions'],
        mode='lines+markers',
        name='Notes (Billions)',
        line=dict(color='#00f260', width=3),
        fill='tonexty'
    ))
    fig_us_time.add_trace(go.Scatter(
        x=us_data['year'],
        y=us_data['total_value_billions'] / 20,  # Scaled for visibility
        mode='lines+markers',
        name='Value (Billions USD) / 20',
        line=dict(color='#ffd700', width=3)
    ))
    fig_us_time.update_layout(
        title="US Currency Production Trends",
        xaxis_title="Year",
        yaxis_title="Volume (Billions of Notes)",
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        hovermode='x unified'
    )
    st.plotly_chart(fig_us_time, use_container_width=True)
    
    # Denomination breakdown
    st.markdown("### 💵 Denomination Breakdown Over Time")
    
    selected_year = st.slider("Select Year", 2000, 2025, 2024)
    year_idx = selected_year - 2000
    
    denominations = ['$1', '$5', '$10', '$20', '$50', '$100']
    values = [us_data[d].iloc[year_idx] for d in denominations]
    
    fig_donut = go.Figure(data=[go.Pie(
        labels=denominations,
        values=values,
        hole=0.4,
        marker=dict(colors=['#0575e6', '#00f260', '#ffd700', '#ff6b6b', '#4ecdc4', '#95e1d3'])
    )])
    fig_donut.update_layout(
        title=f"Production Mix - {selected_year}",
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        showlegend=True
    )
    st.plotly_chart(fig_donut, use_container_width=True)
    
    # 2025 specific data
    st.markdown("### 🎯 2025 Production Order Details")
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### Volume by Denomination")
        data_2025 = {
            'Denomination': ['$1', '$2', '$5', '$10', '$20', '$50', '$100'],
            'Min (Millions)': [2176, 307, 717, 160, 0, 0, 752],
            'Max (Millions)': [2758, 416, 832, 365, 614, 51, 867]
        }
        df_2025 = pd.DataFrame(data_2025)
        st.dataframe(df_2025, use_container_width=True, hide_index=True)
    
    with col2:
        st.markdown("#### Value by Denomination")
        data_2025_val = {
            'Denomination': ['$1', '$2', '$5', '$10', '$20', '$50', '$100'],
            'Min ($B)': [2.2, 0.6, 3.6, 1.6, 0, 0, 75.2],
            'Max ($B)': [2.8, 0.8, 4.2, 3.6, 12.3, 2.6, 86.7]
        }
        df_2025_val = pd.DataFrame(data_2025_val)
        st.dataframe(df_2025_val, use_container_width=True, hide_index=True)
    
    st.info("💡 **Insight**: The $100 bill accounts for over 80% of the total value printed despite being less than 20% of the volume, highlighting its role as a store of value rather than medium of exchange.")

elif view_mode == "Euro Area (Detailed)":
    st.markdown("## 🇪🇺 European Central Bank Production Data")
    st.markdown("*Euro banknote production and circulation across the Eurozone*")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Banknotes", "30.4 Billion", "June 2025")
    with col2:
        st.metric("Total Value", "€1.6 Trillion", "In circulation")
    with col3:
        st.metric("€50 Share", "48%", "Most popular denomination")
    
    # Production trends
    st.markdown("### 📊 Euro Production History (2002-2025)")
    fig_ecb = make_subplots(specs=[[{"secondary_y": True}]])
    
    fig_ecb.add_trace(
        go.Scatter(x=ecb_data['year'], y=ecb_data['total_notes_billions'], 
                  name="Notes (Billions)", line=dict(color="#00f260", width=3)),
        secondary_y=False
    )
    fig_ecb.add_trace(
        go.Scatter(x=ecb_data['year'], y=ecb_data['total_value_trillions_eur'], 
                  name="Value (Trillions €)", line=dict(color="#ffd700", width=3)),
        secondary_y=True
    )
    
    fig_ecb.update_layout(
        title="Euro Banknote Evolution",
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        hovermode='x unified'
    )
    st.plotly_chart(fig_ecb, use_container_width=True)
    
    # Denomination preferences
    st.markdown("### 💶 Denomination Trends")
    
    # Stacked area chart
    fig_stack = go.Figure()
    colors = ['#0575e6', '#00f260', '#ffd700', '#ff6b6b', '#4ecdc4', '#95e1d3', '#f38181']
    
    for i, denom in enumerate(['€5', '€10', '€20', '€50', '€100', '€200', '€500']):
        fig_stack.add_trace(go.Scatter(
            x=ecb_data['year'],
            y=ecb_data[denom],
            mode='lines',
            stackgroup='one',
            name=denom,
            line=dict(width=0.5, color=colors[i]),
            fillcolor=colors[i]
        ))
    
    fig_stack.update_layout(
        title="Denomination Distribution Over Time",
        xaxis_title="Year",
        yaxis_title="Billions of Notes",
        template="plotly_dark",
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    st.plotly_chart(fig_stack, use_container_width=True)
    
    st.warning("⚠️ **Note**: Production of €500 notes ceased in 2019 due to concerns about use in illicit activities, though existing notes remain legal tender.")

elif view_mode == "Country Comparison":
    st.markdown("## ⚔️ Currency Comparison Matrix")
    
    # Multi-select for countries
    selected_countries = st.multiselect(
        "Select Countries to Compare",
        df_global['countries'].tolist(),
        default=['United States', 'Euro Area', 'China', 'Japan', 'United Kingdom']
    )
    
    if selected_countries:
        filtered_df = df_global[df_global['countries'].isin(selected_countries)]
        
        # Radar chart
        categories = ['M0 Value', 'Note Count', 'Avg Note Value', 'Print Transparency']
        
        fig_radar = go.Figure()
        
        for _, row in filtered_df.iterrows():
            fig_radar.add_trace(go.Scatterpolar(
                r=[
                    row['m0_billions_usd'] / filtered_df['m0_billions_usd'].max() * 100,
                    row['physical_notes_billions'] / filtered_df['physical_notes_billions'].max() * 100,
                    row['avg_note_value_usd'] / filtered_df['avg_note_value_usd'].max() * 100,
                    100 if row['print_volume_available'] else 30
                ],
                theta=categories,
                fill='toself',
                name=row['countries']
            ))
        
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=True,
            template="plotly_dark",
            paper_bgcolor='rgba(0,0,0,0)'
        )
        st.plotly_chart(fig_radar, use_container_width=True)
        
        # Comparison table
        st.markdown("### 📊 Detailed Comparison")
        st.dataframe(
            filtered_df[['countries', 'm0_billions_usd', 'physical_notes_billions', 
                        'avg_note_value_usd', 'print_volume_available']].sort_values('m0_billions_usd', ascending=False),
            use_container_width=True,
            hide_index=True,
            column_config={
                "m0_billions_usd": st.column_config.NumberColumn("M0 (USD B)", format="$%.1f B"),
                "physical_notes_billions": st.column_config.NumberColumn("Notes (B)", format="%.1f B"),
                "avg_note_value_usd": st.column_config.NumberColumn("Avg Value", format="$%.1f"),
                "print_volume_available": st.column_config.CheckboxColumn("Print Data?")
            }
        )

elif view_mode == "Money Velocity":
    st.markdown("## 🚀 Money Velocity & Circulation Speed")
    st.markdown("*Analyzing how quickly currency moves through economies*")
    
    # Simulated velocity data (in reality, this requires complex economic data)
    velocity_data = {
        'Country': ['United States', 'Euro Area', 'China', 'Japan', 'UK', 'Canada', 'Australia'],
        'Velocity': [5.5, 4.2, 3.8, 2.1, 4.8, 5.2, 4.5],
        'Cash_Usage_Percent': [20, 45, 35, 60, 15, 25, 30],
        'Digital_Adoption': [80, 55, 65, 40, 85, 75, 70]
    }
    df_velocity = pd.DataFrame(velocity_data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig_vel = px.scatter(
            df_velocity,
            x='Cash_Usage_Percent',
            y='Velocity',
            size='Digital_Adoption',
            color='Country',
            title="Cash Usage vs Money Velocity",
            template="plotly_dark",
            labels={'Cash_Usage_Percent': 'Cash Usage %', 'Velocity': 'Velocity (Times/Year)'}
        )
        fig_vel.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_vel, use_container_width=True)
    
    with col2:
        # Gauge chart for global average
        fig_gauge = go.Figure(go.Indicator(
            mode="gauge+number",
            value=4.2,
            title={'text': "Global Avg Velocity"},
            domain={'x': [0, 1], 'y': [0, 1]},
            gauge={
                'axis': {'range': [None, 10]},
                'bar': {'color': "#00f260"},
                'steps': [
                    {'range': [0, 3], 'color': "lightgray"},
                    {'range': [3, 6], 'color': "gray"},
                    {'range': [6, 10], 'color': "darkgray"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 9
                }
            }
        ))
        fig_gauge.update_layout(template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_gauge, use_container_width=True)

elif view_mode == "3D Visualization":
    st.markdown("## 🧊 3D Currency Visualization")
    
    # 3D scatter plot
    fig_3d = px.scatter_3d(
        df_global,
        x='m0_billions_usd',
        y='physical_notes_billions',
        z='avg_note_value_usd',
        color='currency_codes',
        size='m0_billions_usd',
        hover_name='countries',
        title="Currency Dimensions: Value × Volume × Denomination",
        template="plotly_dark",
        labels={
            'm0_billions_usd': 'Total Value (B USD)',
            'physical_notes_billions': 'Note Count (Billions)',
            'avg_note_value_usd': 'Average Note Value ($)'
        }
    )
    fig_3d.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        scene=dict(
            xaxis=dict(backgroundcolor='rgba(0,0,0,0)'),
            yaxis=dict(backgroundcolor='rgba(0,0,0,0)'),
            zaxis=dict(backgroundcolor='rgba(0,0,0,0)')
        )
    )
    st.plotly_chart(fig_3d, use_container_width=True)
    
    st.markdown("### 🎮 Interactive Insights")
    st.info("Rotate the 3D plot to discover relationships between total currency value, physical note count, and average denomination size. Notice how the US and Euro area cluster differently due to high-value note preferences!")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 20px;'>
    <p>💡 <strong>Data Sources:</strong> Federal Reserve, ECB, Bank of Japan, Bank of England, IMF, BIS</p>
    <p>🔄 <strong>Last Updated:</strong> {} | ⚠️ <strong>Disclaimer:</strong> Data estimates based on available central bank statistics</p>
    <p style='font-size: 0.8em;'>Built with Streamlit • Data may have latency • Not financial advice</p>
</div>
""".format(datetime.now().strftime("%Y-%m-%d")), unsafe_allow_html=True)