import streamlit as st
import pandas as pd
import pickle
import time
from sklearn.datasets import fetch_california_housing
from sklearn.preprocessing import MinMaxScaler

st.title("House Price Prediction Using Machine Learning")

st.write("""
House Price Prediction Using Machine Learning is a data-driven approach
that estimates property prices based on factors such as location, area,
number of rooms, age, and available facilities. Machine learning algorithms
analyze historical housing data to identify patterns and make accurate
predictions.
""")

data = fetch_california_housing()

df = pd.DataFrame(
    data.data,
    columns=data.feature_names
)

df["MedHouseVal"] = data.target

x = df.iloc[:, :-2]

scaler = MinMaxScaler()
scaler.fit_transform(x)

st.sidebar.title("🏠 Select House Features")

all_value = []

for i in x.columns:
    value = st.sidebar.slider(
        f"Select {i} value",
        float(x[i].min()),
        float(x[i].max()),
        float(x[i].mean())
    )
    all_value.append(value)

final_data = pd.DataFrame(
    [all_value],
    columns=x.columns
)

scaled_data = scaler.transform(final_data)

scaled_data = pd.DataFrame(
    scaled_data,
    columns=x.columns
)

with open("house_price_prediction.pkl", "rb") as f:
    model = pickle.load(f)

price = model.predict(scaled_data)[0]

with st.spinner("Wait for price prediction..."):
    time.sleep(2)

st.success(f"Predicted price is: ${round(price * 100000, 2)}")
