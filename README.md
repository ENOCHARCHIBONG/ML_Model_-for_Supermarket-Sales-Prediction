Supermarket Sales Prediction Using Machine Learning
📌 Project Overview

This project develops a machine learning model to predict the total sales of supermarket transactions based on customer, product, and transaction details. Accurate sales prediction helps supermarkets improve inventory management, staffing, pricing strategies, and overall business planning.

The project follows an end-to-end machine learning workflow, including data preprocessing, exploratory data analysis (EDA), feature engineering, model development, model evaluation, and deployment using Streamlit.

🎯 Project Objectives
Analyze the supermarket sales dataset and identify factors that influence total sales.
Build multiple machine learning regression models to predict transaction sales.
Evaluate and compare model performance using appropriate regression metrics.
Select the best-performing model for deployment.
Develop a user-friendly web application for real-time sales prediction.
Generate business insights that support strategic decision-making.
📂 Dataset

Dataset: Supermarket Sales Dataset

The dataset contains transaction records from supermarket branches, including customer demographics, product information, payment methods, ratings, and sales details.

Features Used
Branch
City
Customer Type
Gender
Product Line
Unit Price
Quantity
Payment Method
Rating
Year
Month
Day
Weekday
Hour
Target Variable
Sales
🛠 Technologies Used
Python
Pandas
NumPy
Matplotlib
Seaborn
Scikit-learn
Joblib
Streamlit
Jupyter Notebook
📊 Exploratory Data Analysis (EDA)

The dataset was explored to understand sales patterns and customer behavior.

Key analyses included:

Distribution of sales
Sales by product line
Sales by branch
Sales by city
Payment method distribution
Customer type analysis
Gender analysis
Correlation analysis
Feature importance analysis

⚙ Data Preprocessing

The following preprocessing steps were applied:

Handling missing values using SimpleImputer
Encoding categorical variables using OneHotEncoder
Scaling numerical variables using StandardScaler
Combining preprocessing steps using ColumnTransformer
Building reusable preprocessing pipelines with Pipeline
🤖 Machine Learning Models

Five regression algorithms were developed and compared:

Linear Regression
Decision Tree Regressor
Random Forest Regressor
Gradient Boosting Regressor
Extra Trees Regressor

📈 Model Evaluation
The models were evaluated using:

Mean Absolute Error (MAE)
Root Mean Squared Error (RMSE)
R² Score
Model Performance
Model			MAE	RMSE	R² Score
Extra Trees		3.33	27.08	0.9996
Gradient Boosting	7.88	112.14	0.9983
Random Forest		7.60	128.26	0.9980
Decision Tree		10.35	247.32	0.9962
Linear Regression	59.54	6383.64	0.9019
Best Model

The Extra Trees Regressor achieved the best performance and was selected as the final model for deployment.

📌 Feature Importance

Feature importance analysis showed that the most influential variables in predicting supermarket sales include:

Unit Price
Quantity
Product Line
Branch
Payment Method
Customer Type
Rating
💼 Business Insights

The project provides several valuable insights:

Unit Price and Quantity are the strongest drivers of transaction sales.
Sales vary across product lines and supermarket branches.
Customer purchasing patterns differ by payment method and customer type.
Sales forecasting can improve inventory planning and reduce stock shortages.
Predicted sales can support budgeting, staffing, and promotional planning.
Data-driven insights can help management optimize business performance.
🌐 Model Deployment

The trained Extra Trees model was saved using Joblib and deployed as an interactive web application using Streamlit.

The application allows users to:

Enter transaction details
Predict total sales instantly
Simulate different sales scenarios