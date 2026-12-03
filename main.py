import streamlit as st

st.set_page_config(page_title="Energy App", layout="wide")

pages = {
    "Home": st.Page("home.py", title="Home", icon="🏠"),
    "Predictor": st.Page("app.py", title="Predictor", icon="📈"),
    "Classifier": st.Page("classifier.py", title="Classifier", icon="🤖"),
    "Explainability": st.Page("shap_page.py", title="Explainability", icon="🔍"),
    "About": st.Page("about.py", title="About", icon="ℹ️"),
}

pg = st.navigation(pages)
pg.run()
