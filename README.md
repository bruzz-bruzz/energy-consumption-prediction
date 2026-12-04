# Energy Consumption Prediction

[![Python Version](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-orange.svg)](https://streamlit.io/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

This project provides a comprehensive dashboard to analyze and predict building energy consumption using machine learning.

## 🚀 Live App
[Access the Application](https://27r692ndptjru2ihqq4k.streamlit.app/about)

## 📊 Dataset
The model is trained on the [Energy Consumption Prediction dataset](https://www.kaggle.com/datasets/mrsimple07/energy-consumption-prediction).

## 📈 Model Performance
Our `CatBoostRegressor` model demonstrates the following performance metrics:

| Metric | Value |
| :--- | :--- |
| **R² Score** | 0.5652 |
| **Mean Absolute Error (MAE)** | 4.2729 |
| **Mean Absolute Percentage Error (MAPE)** | 0.0566 |
| **Mean Squared Error (MSE)** | 28.4789 |

## 🛠️ Features
- **Predictive Analytics:** Real-time energy consumption classification (Low, Medium, High).
- **Explainability:** Integrated SHAP (SHapley Additive exPlanations) values to interpret why a specific prediction was made.
- **Interactive UI:** User-friendly controls for building parameters like temperature, occupancy, and equipment usage.

## 📜 License
This project is licensed under the MIT License - see the LICENSE file for details.

## ⚙️ How to Run Locally
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the Streamlit app:
   ```bash
   streamlit run streamlit_app.py
   ```
