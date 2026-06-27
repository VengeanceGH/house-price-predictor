# House Price Predictor

A machine learning web app that predicts California house prices in real time based on neighborhood and property features.

## 🛠️ Tech Stack

Python, Streamlit, Scikit-learn, Joblib, Pandas

## 📊 What it does

The app loads a pre-trained regression model and lets users input eight housing features — including median income, house age, average rooms, and geographic coordinates — then instantly returns an estimated property price. It also ships with exploratory data analysis visuals (EDA plots, feature importance chart, and predictions chart) generated during model development to give context on how the model was built and what drives its predictions.

## 🎯 Key Insight

Median income (MedInc) and geographic location (Latitude/Longitude) are by far the strongest predictors of California house prices, dwarfing structural features like room count or house age.

## 🚀 Run it locally

```bash
git clone https://github.com/VengeanceGH/house-price-predictor.git
cd house-price-predictor
pip install -r requirements.txt
streamlit run house_app.py
```

## 📁 Project Structure

```
house-price-predictor/
├── house_app.py            # Streamlit web application
├── house_model.pkl         # Pre-trained regression model (joblib)
├── columns.json            # Feature column names for model input
├── requirements.txt        # Python dependencies
├── eda_plots.png           # Exploratory data analysis visuals
├── feature_importance.png  # Feature importance chart
└── predictions.png         # Model predictions vs actual values
```

## 📸 Screenshots

**EDA Plots**
![EDA Plots](eda_plots.png)

**Feature Importance**
![Feature Importance](feature_importance.png)

**Model Predictions**
![Predictions](predictions.png)
