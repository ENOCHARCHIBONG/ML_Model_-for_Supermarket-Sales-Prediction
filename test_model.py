import joblib

print("Loading model...")

model = joblib.load("extra_trees_sales_model.pkl")

print("Model loaded successfully!")

print(model)