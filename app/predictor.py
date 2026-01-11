import joblib
import pandas as pd
import os

# Define path to the saved model
MODEL_PATH = os.path.join(os.path.dirname(__file__), '../models/regression_model.pkl')

def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(f"Model not found at {MODEL_PATH}. Run your Regression notebook first!")
    return joblib.load(MODEL_PATH)

def predict_traffic(city, hour, day_of_week):
    """
    Predicts lanes blocked based on user input.
    """
    model = load_model()
    
    # Create a DataFrame with exactly the same columns used in training
    input_data = pd.DataFrame({
        'City': [city],
        'Hour': [hour],
        'Day_of_Week': [day_of_week]
    })
    
    # Predict
    prediction = model.predict(input_data)
    return round(prediction[0], 2)