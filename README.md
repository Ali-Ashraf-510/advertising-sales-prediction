# Sales Prediction Flask Web Application

## Overview
This is a web application that uses a Linear Regression model to predict sales based on advertising spend across different channels (TV, Radio, Newspaper). The model was trained using machine learning techniques and is deployed using Flask.

## Features
- 🎯 **Sales Prediction**: Predict sales based on advertising spend
- 📊 **Interactive Web Interface**: User-friendly form for input
- 🔮 **Real-time Predictions**: Instant results with confidence intervals
- 📱 **Responsive Design**: Works on desktop and mobile devices
- 🤖 **Machine Learning**: Powered by scikit-learn Linear Regression

## Project Structure
```
Linear Regression 2/
├── app.py                          # Flask web application
├── notebook.ipynb                  # Jupyter notebook with model training
├── advertising.csv                 # Training dataset
├── requirements.txt                # Python dependencies
├── README.md                      # This file
├── models/                        # Saved model files
│   ├── linear_regression_model.pkl # Trained model
│   ├── preprocessor.pkl           # Feature scaler
│   └── feature_names.pkl          # Feature names
└── templates/
    └── index.html                 # Web interface template
```

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Train the Model (Optional)
If you want to retrain the model, run the Jupyter notebook:
```bash
jupyter notebook notebook.ipynb
```
Execute all cells to train and save the model.

### Step 3: Run the Flask Application
```bash
python app.py
```

### Step 4: Access the Web Application
Open your web browser and navigate to:
```
http://localhost:5000
```

## Usage

1. **Open the Web App**: Navigate to `http://localhost:5000` in your browser
2. **Enter Advertising Spend**: Fill in the form with your advertising expenses:
   - TV advertising spend ($)
   - Radio advertising spend ($)
   - Newspaper advertising spend ($)
3. **Get Prediction**: Click "Predict Sales" to get your sales forecast
4. **Review Results**: The app will show:
   - Predicted sales amount
   - Confidence interval
   - Summary of your input values

## API Endpoints

### GET /
- Returns the main web interface

### POST /predict
- Accepts form data with advertising spend values
- Returns JSON with prediction results
- Example response:
```json
{
    "success": true,
    "prediction": 15.2,
    "confidence_lower": 13.7,
    "confidence_upper": 16.8,
    "input_values": {
        "TV": 100.0,
        "Radio": 50.0,
        "Newspaper": 25.0
    }
}
```

### GET /api/model-info
- Returns information about the model
- Example response:
```json
{
    "model_type": "Linear Regression",
    "features": ["TV", "Radio", "Newspaper"],
    "target": "Sales",
    "description": "Predicts sales based on advertising spend across different channels"
}
```

## Model Information
- **Algorithm**: Linear Regression
- **Features**: TV, Radio, Newspaper advertising spend
- **Target**: Sales (in thousands of units)
- **Preprocessing**: StandardScaler for feature normalization
- **Performance Metrics**: Available in the Jupyter notebook

## Technologies Used
- **Backend**: Flask (Python web framework)
- **Machine Learning**: scikit-learn
- **Data Processing**: pandas, numpy
- **Model Persistence**: joblib
- **Frontend**: HTML, CSS, JavaScript
- **Styling**: Custom CSS with modern design

## Troubleshooting

### Common Issues

1. **ModuleNotFoundError**
   - Make sure you've installed all dependencies: `pip install -r requirements.txt`

2. **Model files not found**
   - Run the Jupyter notebook to generate the model files
   - Ensure the `models/` directory exists with the .pkl files

3. **Port already in use**
   - Change the port in `app.py`: `app.run(debug=True, port=5001)`

4. **Permission errors**
   - Run the command prompt as administrator (Windows)
   - Use `sudo` on Linux/Mac if needed

## Future Enhancements
- [ ] Add model retraining functionality
- [ ] Include more advanced regression models
- [ ] Add data visualization charts
- [ ] Implement user authentication
- [ ] Add batch prediction capability
- [ ] Deploy to cloud platforms (AWS, Heroku, etc.)

## Contributing
Feel free to fork this project and submit pull requests for improvements!

## License
This project is open source and available under the MIT License.