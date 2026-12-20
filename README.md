# 🏠 House Price Prediction

A machine learning project that predicts house prices based on property-related features and integrates the trained model with a web application for real-time predictions.

## 📌 Project Overview

This project covers the complete machine learning workflow:

**Data Collection → Data Preprocessing → Exploratory Data Analysis → Feature Engineering → Model Training → Model Evaluation → Model Selection → Model Saving → Web Integration → Prediction**

The trained ML model is integrated with a website where users can provide property details and receive an estimated house price.

## ✨ Features

* House price prediction using Machine Learning
* Data preprocessing and cleaning
* Exploratory Data Analysis (EDA)
* Feature engineering and feature selection
* Multiple ML algorithms training and comparison
* Model evaluation using appropriate regression metrics
* Best model selection
* Trained model serialization
* Backend API for predictions
* Web-based prediction interface
* Real-time prediction from user-provided property details

## 🧠 Machine Learning Workflow

###  Model Evaluation

The trained models are evaluated using regression metrics such as:

* **MAE** — Mean Absolute Error
* **MSE** — Mean Squared Error
* **RMSE** — Root Mean Squared Error

The models are compared and the best-performing model is selected.

### 7. Model Saving

After selecting the best model, it is serialized and saved so that it can be reused without retraining every time the application starts.

formats:

```text
house_price_prediction.pkl
```

The preprocessing pipeline/scaler/encoder should also be saved when required so that prediction-time preprocessing remains consistent with training.

## 🌐 Web Integration

The trained model is integrated with a web application.

## 🛠️ Technologies Used

### Machine Learning

* Python
* NumPy
* Pandas
* Matplotlib
* Seaborn
* Scikit-learn

### Web Application

* Streamlit


## 🚀 How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/manan-korpe/house_price_prediction.git
cd house-price-prediction
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Backend

```bash
streamlit run app.py
```

**Manan Korpe**

GitHub: `https://github.com/manan-korpe`

---
