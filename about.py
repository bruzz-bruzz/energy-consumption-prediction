import streamlit as st

st.title("ℹ️ About the Project")
st.markdown("""
### Project Overview
The Energy Intelligence Dashboard was developed to bridge the gap between complex 
building data and actionable insights. By using historical telemetry data (Temperature, 
Occupancy, HVAC, Lighting, etc.), we aim to provide building managers with tools to 
optimize energy efficiency.

### Technology Stack
*   **Machine Learning:** Linear Regression model, trained on historical data.
*   **Explainability (XAI):** Integrated SHAP (SHapley Additive exPlanations) to provide 
    transparent and interpretable AI outcomes.
*   **Frontend:** Built using Streamlit, a high-performance framework for data-driven 
    web applications.
*   **Data Processing:** Pandas and NumPy for efficient feature engineering and data manipulation.

### Methodology
1.  **Data Collection:** We aggregate environmental and building usage telemetry.
2.  **Training:** The model is trained on cleaned, pre-processed datasets to recognize 
    patterns associated with energy consumption.
3.  **Inference & Explainability:** Predictions are processed alongside SHAP analysis 
    to offer immediate transparency on *why* the model predicted a specific outcome.

### Future Work
We are actively looking into:
- Real-time data streaming integration.
- Advanced deep learning models (LSTM) for time-series forecasting.
- Automated alert systems based on anomalous energy consumption detection.
""")
st.markdown("---")
st.markdown(
    """
<div style="text-align: center; padding: 20px;">
    <p>Made by bruzz-bruzz</p>
    <div style="display: flex; justify-content: center; gap: 20px;">
        <a href="https://github.com/bruzz-bruzz" target="_blank">GitHub Profile</a>
        <a href="https://github.com/bruzz-bruzz/energy-consumption-prediction" target="_blank">GitHub Repository</a>
    </div>
</div>
""",
    unsafe_allow_html=True,
)