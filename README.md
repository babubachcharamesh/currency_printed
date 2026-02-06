# 💰 Global Currency Intelligence Dashboard

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)
![Python](https://img.shields.io/badge/python-3.12%2B-blue)
![Streamlit](https://img.shields.io/badge/streamlit-1.54.0-FF4B4B)

A state-of-the-art real-time visualization dashboard tracking global physical currency circulation, specifically focusing on M0 money supply, banknote production statistics, and denomination breakdowns across major economies.

## 🌟 Features

- **Global Overview**: Interactive choropleth maps and treemaps validating M0 money supply distribution.
- **Detailed US Analysis**: Deep dive into Federal Reserve print orders, historical production volume (2000-2025), and denomination mix.
- **Eurozone Insights**: Comprehensive data on ECB banknote production, circulation value, and denomination trends.
- **Comparative Matrix**: Radar charts allowing direct comparison of currency metrics between nations.
- **3D Visualization**: Interactive 3D scatter plots exploring the relationship between value, volume, and unit cost.
- **Money Velocity**: Analysis of circulation speed vs digital adoption.

## 🚀 Demo

Live App: [Link to your Streamlit Cloud App](https://share.streamlit.io/) *(Replace with your actual deployment URL)*

## 🛠️ Installation (Local)

To run this application locally, follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/currency-print.git
    cd currency-print
    ```

2.  **Install dependencies:**
    It is recommended to use a virtual environment.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application:**
    ```bash
    streamlit run main.py
    ```

## ☁️ Deployment (Streamlit Community Cloud)

1.  **Push to GitHub:** Ensure your code (including `main.py` and `requirements.txt`) is pushed to a GitHub repository.
2.  **Connect to Streamlit:**
    - Go to [share.streamlit.io](https://share.streamlit.io/).
    - Log in with your GitHub account.
3.  **Deploy:**
    - Click "New app".
    - Select your repository, branch, and main file (`main.py`).
    - Click "Deploy".
    
    Streamlit will automatically detect `requirements.txt` and install the necessary packages.

## 📊 Data Sources

- **Federal Reserve**: Currency Print Orders and destruction data.
- **European Central Bank (ECB)**: Banknote production and circulation statistics.
- **Bank of Japan**: Banknote and coins in circulation.
- **Bank of England**: Banknote statistics.
- **IMF / World Bank**: Global M0 money supply aggregates.

---

*Note: This dashboard is for educational and visualization purposes. Data estimates are based on available central bank statistics and may have latency.*
