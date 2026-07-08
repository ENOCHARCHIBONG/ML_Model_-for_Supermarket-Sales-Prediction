import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("extra_trees_sales_model.pkl")

st.title("Supermarket Sales Prediction")
st.write("Predict the total sales of a supermarket transaction.")

# -------------------------
# User Inputs
# -------------------------

branch = st.selectbox("Branch", ["A", "B", "C"])

city = st.selectbox(
    "City",
    ["Yangon", "Naypyitaw", "Mandalay"]
)

customer_type = st.selectbox(
    "Customer Type",
    ["Member", "Normal"]
)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

product_line = st.selectbox(
    "Product Line",
    [
        "Electronic accessories",
        "Fashion accessories",
        "Food and beverages",
        "Health and beauty",
        "Home and lifestyle",
        "Sports and travel"
    ]
)

unit_price = st.number_input(
    "Unit Price",
    min_value=0.0
)

quantity = st.number_input(
    "Quantity",
    min_value=1,
    step=1
)

payment = st.selectbox(
    "Payment Method",
    ["Cash", "Credit card", "Ewallet"]
)

rating = st.slider(
    "Rating",
    1.0,
    10.0,
    5.0
)

year = st.number_input(
    "Year",
    value=2019
)

month = st.selectbox(
    "Month",
    list(range(1,13))
)

day = st.slider(
    "Day",
    1,
    31,
    15
)

weekday = st.selectbox(
    "Weekday",
    [
        "Monday",
        "Tuesday",
        "Wednesday",
        "Thursday",
        "Friday",
        "Saturday",
        "Sunday"
    ]
)

hour = st.slider(
    "Hour",
    0,
    23,
    12
)

# -------------------------
# Prediction
# -------------------------

if st.button("Predict Sales"):

    input_data = pd.DataFrame({
        "Branch":[branch],
        "City":[city],
        "Customer type":[customer_type],
        "Gender":[gender],
        "Product line":[product_line],
        "Unit price":[unit_price],
        "Quantity":[quantity],
        "Payment":[payment],
        "Rating":[rating],
        "Year":[year],
        "Month":[month],
        "Day":[day],
        "Weekday":[weekday],
        "Hour":[hour]
    })

    prediction = model.predict(input_data)

    st.success(
        f"Predicted Sales: ${prediction[0]:,.2f}"
    )