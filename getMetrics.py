import pandas as pd
from catboost import CatBoostRegressor
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error, mean_absolute_percentage_error, mean_squared_error
model = CatBoostRegressor(
    random_state=42,
    iterations=550,         
    learning_rate=0.015,
    depth=8,         
    verbose=0
)
data = pd.read_csv("data.csv",index_col=False)
data['Timestamp'] = pd.to_datetime(data['Timestamp'])
data['Hour'] = data['Timestamp'].dt.hour
data['Month'] = data['Timestamp'].dt.month
data['DayOfYear'] = data['Timestamp'].dt.dayofyear
data['HVACUsage'] = data['HVACUsage'].map({'On':1,'Off':0})
data['LightingUsage'] = data['LightingUsage'].map({'On':1,'Off':0})
data['Holiday'] = data['Holiday'].map({'Yes':1,'No':0})
data = data.drop(columns=['Timestamp'])
data['DayOfWeek'] = data['DayOfWeek'].map({
    'Monday':0,
    'Tuesday':1,
    'Wednesday':2,
    'Thursday':3,
    'Friday':4,
    'Saturday':5,
    'Sunday':6
})
x,y = data,data['EnergyConsumption']
x = x.drop(columns=['EnergyConsumption'])
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)
model.fit(x_train,y_train)
pred = model.predict(x_test)
r2 = r2_score(y_test,pred)
mae = mean_absolute_error(y_test,pred)
mape = mean_absolute_percentage_error(y_test,pred)
mse = mean_squared_error(y_test,pred)
print(f'R2 Score: {r2:.4f}')
print(f'Mean Absolute Error: {mae:.4f}')
print(f'Mean Absolute Percentage Error: {mape:.4f}')
print(f'Mean Squared Error: {mse:.4f}')