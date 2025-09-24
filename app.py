from flask import Flask, render_template, request, jsonify
import joblib
import numpy as np
import pandas as pd
import os

app = Flask(__name__)

# Load the saved model and preprocessor
model = joblib.load('models/linear_regression_model.pkl')
preprocessor = joblib.load('models/preprocessor.pkl')
feature_names = joblib.load('models/feature_names.pkl')

@app.route('/')
def index():
    """Render the main page with the prediction form"""
    return render_template('index.html', features=feature_names)

@app.route('/predict', methods=['POST'])
def predict():
    """Handle prediction requests"""
    try:
        # Get input data from the form
        input_data = {}
        for feature in feature_names:
            input_data[feature] = float(request.form[feature])
        
        # Convert to DataFrame
        input_df = pd.DataFrame([input_data])
        
        # Apply preprocessing (scaling)
        input_scaled = preprocessor.transform(input_df)
        
        # Make prediction
        prediction = model.predict(input_scaled)[0]
        
        # Calculate confidence interval (simple approximation)
        # In a real application, you might want to use more sophisticated methods
        confidence = abs(prediction * 0.1)  # Simple 10% confidence interval
        
        return jsonify({
            'success': True,
            'prediction': round(prediction, 2),
            'confidence_lower': round(prediction - confidence, 2),
            'confidence_upper': round(prediction + confidence, 2),
            'input_values': input_data
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        })

@app.route('/api/model-info')
def model_info():
    """Return information about the model"""
    return jsonify({
        'model_type': 'Linear Regression',
        'features': feature_names,
        'target': 'Sales',
        'description': 'Predicts sales based on advertising spend across different channels'
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)