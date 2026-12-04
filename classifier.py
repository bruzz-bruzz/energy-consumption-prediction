import streamlit as st
import pandas as pd
import joblib
import numpy as np
import shap
import altair as alt

# Load the trained model
@st.cache_resource
def load_model():
    return joblib.load('energy_model.pkl')

@st.cache_data
def get_data():
    data = pd.read_csv("data.csv")
    data['Timestamp'] = pd.to_datetime(data['Timestamp'])
    data['Hour'] = data['Timestamp'].dt.hour
    data['Month'] = data['Timestamp'].dt.month
    data['DayOfYear'] = data['Timestamp'].dt.dayofyear
    data['HVACUsage'] = data['HVACUsage'].map({'On':1,'Off':0})
    data['LightingUsage'] = data['LightingUsage'].map({'On':1,'Off':0})
    data['Holiday'] = data['Holiday'].map({'Yes':1,'No':0})
    data = data.drop(columns=['Timestamp'])
    data['DayOfWeek'] = data['DayOfWeek'].map({
        'Monday':0, 'Tuesday':1, 'Wednesday':2, 'Thursday':3,
        'Friday':4, 'Saturday':5, 'Sunday':6
    })
    return data.drop(columns=['EnergyConsumption'])

model = load_model()
X_background = get_data()

st.set_page_config(layout="wide")
st.title("🤖 Energy Usage Classifier")
st.write("Categorize energy consumption based on building parameters.")

with st.form("classifier_form"):
    col1, col2 = st.columns(2)
    with col1:
        temperature = st.number_input("Temperature", value=25.0)
        humidity = st.number_input("Humidity", value=45.0)
        square_footage = st.number_input("Square Footage", value=1500.0)
        occupancy = st.number_input("Occupancy", value=5, min_value=0, max_value=10)
        renewable = st.number_input("Renewable Energy", value=15.0)
        hour = st.slider("Hour", 0, 23, 12)
    with col2:
        hvac = st.selectbox("HVAC Usage", ["On", "Off"])
        lighting = st.selectbox("Lighting Usage", ["On", "Off"])
        day_of_week = st.selectbox("Day of Week", ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'])
        holiday = st.selectbox("Holiday", ["Yes", "No"])
        month = st.slider("Month", 1, 12, 1)
        day_of_year = st.slider("Day of Year", 1, 365, 1)

    submit = st.form_submit_button("Classify Usage")

if submit:
    input_data = pd.DataFrame({
        'Temperature': [temperature],
        'Humidity': [humidity],
        'SquareFootage': [square_footage],
        'Occupancy': [occupancy],
        'HVACUsage': [1 if hvac == 'On' else 0],
        'LightingUsage': [1 if lighting == 'On' else 0],
        'RenewableEnergy': [renewable],
        'DayOfWeek': [{'Monday':0, 'Tuesday':1, 'Wednesday':2, 'Thursday':3, 'Friday':4, 'Saturday':5, 'Sunday':6}[day_of_week]],
        'Holiday': [1 if holiday == 'Yes' else 0],
        'Hour': [hour],
        'Month': [month],
        'DayOfYear': [day_of_year]
    })
    
    pred = model.predict(input_data)[0]
    
    if pred < 71.5:
        category, color = "Low", "green"
    elif pred < 82.9:
        category, color = "Medium", "orange"
    else:
        category, color = "High", "red"
        
    st.markdown(f"### Predicted Energy Level: :{color}[{category}]")
    st.write(f"Estimated consumption: {pred:.2f} kWh")
    
    st.markdown("---")
    st.subheader("Why this classification?")
    
    explainer = shap.Explainer(model, X_background)
    shap_values = explainer(input_data)
    
    shap_data = pd.DataFrame({
        'Feature': shap_values.feature_names,
        'Impact': shap_values.values[0]
    })
    
    c1, c2 = st.columns([1, 1])
    
    with c1:
        st.write("### Impact Table")
        st.dataframe(shap_data.sort_values(by='Impact', ascending=False).style.background_gradient(cmap="coolwarm"), use_container_width=True, height=500)
    
    with c2:
        st.write("### Impact Chart")
        chart = alt.Chart(shap_data).mark_bar().encode(
            x='Impact',
            y=alt.Y('Feature', sort='-x'),
            color=alt.condition(
                alt.datum.Impact > 0,
                alt.value('red'),
                alt.value('blue')
            )
        ).properties(height=500)
        st.altair_chart(chart, use_container_width=True)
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