import pandas as pd
from prophet import Prophet
import joblib

# Load your dataset
data = pd.read_csv("myapp/price_data.csv")

# ✅ Adjust column names to match Prophet's expected names
# Prophet needs 'ds' (date) and 'y' (value)
data.columns = ['ds', 'y']

# Make sure the 'ds' column is a datetime type
data['ds'] = pd.to_datetime(data['ds'])

# Initialize and train the Prophet model
model = Prophet()
model.fit(data)

# Save the trained model
joblib.dump(model, "model.pkl")

print("✅ Model trained and saved successfully as model.pkl")
