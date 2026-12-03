import streamlit as st

# Define the navigation structure
pages = {
    "Navigation": [
        st.Page("home.py", title="Home", icon="🏠"),
        st.Page("classifier.py", title="Predictor", icon="⚡"),
        st.Page("about.py", title="About", icon="ℹ️"),
    ],
}

# Execute navigation
pg = st.navigation(pages)
pg.run()