import os
import sys
import joblib
import pandas as pd
import pickle
import tkinter as tk
from tkinter import ttk, messagebox
import sklearn
import numpy as np


def resource_path(relative_path):
  try:
    base_path = sys._MEIPASS
  except AttributeError:
    base_path = os.path.abspath(".")
  return os.path.join(base_path, relative_path)


with open(resource_path("customer_churn_model.pkl"), "rb") as f:
  model_data = pickle.load(f)

loaded_model = model_data["model"]
feature_names = model_data["features_names"]


# Separate categorical & numeric columns
categorical_groups = {
    'gender': ['Female', 'Male'],
    'SeniorCitizen': [0, 1],
    'Partner': ['Yes', 'No'],
    'Dependents': ['No', 'Yes'],
    'PhoneService': ['No', 'Yes'],
    'MultipleLines': ['No phone service', 'No', 'Yes'],
    'InternetService': ['DSL', 'Fiber optic', 'No'],
    'OnlineSecurity': ['No', 'Yes', 'No internet service'],
    'OnlineBackup': ['Yes', 'No', 'No internet service'],
    'DeviceProtection': ['No', 'Yes', 'No internet service'],
    'TechSupport': ['No', 'Yes', 'No internet service'],
    'StreamingTV': ['No', 'Yes', 'No internet service'],
    'StreamingMovies': ['No', 'Yes', 'No internet service'],
    'Contract': ['Month-to-month', 'One year', 'Two year'],
    'PaperlessBilling': ['Yes', 'No'],
    'PaymentMethod': ['Electronic check', 'Mailed check', 'Bank transfer (automatic)', 'Credit card (automatic)']
}

numeric_features = ["tenure","TotalCharges","MonthlyCharges"]



"""
for feat in feature_names:
    if "_" in feat:  # one-hot encoded categorical
        col, val = feat.split("_", 1)
        if col not in categorical_groups:
            categorical_groups[col] = []
        categorical_groups[col].append(val)
    else:  # numeric column
        numeric_features.append(feat)
"""


# Create Tkinter window
root = tk.Tk()
root.title("Customer Churn Prediction")

input_widgets = {}
row_num = 0

# Numeric inputs
for num_feat in numeric_features:
    tk.Label(root, text=num_feat + ":").grid(row=row_num, column=0, padx=5, pady=5, sticky="w")
    entry = tk.Entry(root)
    entry.grid(row=row_num, column=1, padx=5, pady=5)
    input_widgets[num_feat] = entry
    row_num += 1

# Categorical dropdowns
for cat_feat, options in categorical_groups.items():
    tk.Label(root, text=cat_feat + ":").grid(row=row_num, column=0, padx=5, pady=5, sticky="w")
    var = tk.StringVar(value=options[0])
    dropdown = ttk.OptionMenu(root, var, options[0], *options)
    dropdown.grid(row=row_num, column=1, padx=5, pady=5)
    input_widgets[cat_feat] = var
    row_num += 1

# Predict function
def predict():
    try:
        input_vector = np.zeros(len(feature_names))
        
        # Fill numeric features
        for feat in numeric_features:
            val = float(input_widgets[feat].get())
            idx = feature_names.index(feat)
            input_vector[idx] = val
        
        # Fill categorical one-hot values
        for cat_feat, options in categorical_groups.items():
            selected_val = input_widgets[cat_feat].get()
            col_name = f"{cat_feat}_{selected_val}"
            if col_name in feature_names:
                idx = feature_names.index(col_name)
                input_vector[idx] = 1
        
        # Predict with model
        prediction = loaded_model.predict([input_vector])[0]
        
        # Show human-readable text
        if prediction == 1:
            result_text = "Customer is likely to churn."
        else:
            result_text = "Customer is not likely to churn."
        
        messagebox.showinfo("Prediction Result", result_text)
    
    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers for numeric fields.")

# Predict button
tk.Button(root, text="Predict", command=predict).grid(row=row_num, column=0, columnspan=2, pady=10)

root.mainloop()
