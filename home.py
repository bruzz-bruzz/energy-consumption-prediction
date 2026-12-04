import streamlit as st

st.title("🏠 Energy Intelligence Dashboard")
st.markdown("""
Welcome to the **Energy Intelligence Dashboard**, your central hub for monitoring, 
predicting, and understanding building energy consumption.

This platform leverages machine learning to help you make data-driven decisions 
regarding your facility's energy usage.

### Available Tools:
*   **📈 Predictor:** Get precise, model-based forecasts for energy consumption 
    based on your real-time building parameters.
*   **🤖 Classifier:** Instantly categorize your energy usage levels (Low, Medium, 
    or High) with AI-powered insights.
*   **🔍 Explainability:** Dive deep into the decision-making process of the model.
    Understand exactly which factors are driving your energy consumption peaks.
*   **ℹ️ About:** Learn more about the underlying technology and methodology 
    behind this project.

*Navigate using the sidebar to get started.*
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