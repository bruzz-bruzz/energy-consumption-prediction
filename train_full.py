import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# Load full data
data = pd.read_csv("data.csv")
data['Timestamp'] = pd.to_datetime(data['Timestamp'])

# Feature Engineering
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

# Prepare final model data
x = data.drop(columns=['EnergyConsumption'])
y = data['EnergyConsumption']

# Train on full dataset
model = LinearRegression(n_jobs=-1)
model.fit(x, y)

# Save the trained model
joblib.dump(model, 'energy_model.pkl')
print("Model trained on full dataset and saved as 'energy_model.pkl'.")
