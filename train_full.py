import pandas as pd
from catboost import CatBoostRegressor
import joblib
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
x = data.drop(columns=['EnergyConsumption'])
y = data['EnergyConsumption']
model = CatBoostRegressor(
    random_state=42,
    iterations=550,         
    learning_rate=0.015,
    depth=8,         
    verbose=0
)
model.fit(x, y)
joblib.dump(model, 'energy_model.pkl',compress=3)