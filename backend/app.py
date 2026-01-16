"""
Flask REST API for Stock Price Prediction
This API provides endpoints for predicting stock prices using Machine Learning
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from model import predictor
import logging

# Initialize Flask app
app = Flask(__name__)

# Enable CORS to allow frontend requests
CORS(app)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@app.route('/', methods=['GET'])
def home():
    """
    Home endpoint to check if API is running
    
    Returns:
        dict: Welcome message
    """
    return jsonify({
        'message': 'Stock Price Prediction API',
        'version': '1.0',
        'status': 'running'
    }), 200


@app.route('/predict', methods=['POST'])
def predict():
    """
    Predict the next-day stock price
    
    Expected JSON request:
    {
        "symbol": "AAPL"
    }
    
    Returns:
        dict: Prediction result or error message
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate input
        if not data or 'symbol' not in data:
            return jsonify({
                'status': 'error',
                'message': 'Missing required field: symbol'
            }), 400
        
        symbol = data['symbol'].upper().strip()
        
        # Validate symbol format (basic validation)
        if not symbol or len(symbol) > 5 or not symbol.isalpha():
            return jsonify({
                'status': 'error',
                'message': 'Invalid stock symbol format'
            }), 400
        
        logger.info(f"Predicting price for symbol: {symbol}")
        
        # Make prediction
        result = predictor.predict(symbol)
        
        # Return appropriate HTTP status code
        if result['status'] == 'error':
            return jsonify(result), 400
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in /predict endpoint: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': 'Internal server error'
        }), 500


@app.route('/train', methods=['POST'])
def train():
    """
    Train the ML model on historical data for a specific stock
    
    Expected JSON request:
    {
        "symbol": "AAPL"
    }
    
    Returns:
        dict: Training result or error message
    """
    try:
        # Get JSON data from request
        data = request.get_json()
        
        # Validate input
        if not data or 'symbol' not in data:
            return jsonify({
                'status': 'error',
                'message': 'Missing required field: symbol'
            }), 400
        
        symbol = data['symbol'].upper().strip()
        
        logger.info(f"Training model for symbol: {symbol}")
        
        # Train the model
        result = predictor.train(symbol)
        
        # Return appropriate HTTP status code
        if result['status'] == 'error':
            return jsonify(result), 400
        
        return jsonify(result), 200
        
    except Exception as e:
        logger.error(f"Error in /train endpoint: {str(e)}")
        return jsonify({
            'status': 'error',
            'message': 'Internal server error'
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """
    Health check endpoint
    
    Returns:
        dict: API health status
    """
    return jsonify({
        'status': 'healthy',
        'api': 'Stock Price Prediction API',
        'model_trained': predictor.is_trained
    }), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        'status': 'error',
        'message': 'Endpoint not found'
    }), 404


@app.errorhandler(405)
def method_not_allowed(error):
    """Handle 405 errors"""
    return jsonify({
        'status': 'error',
        'message': 'Method not allowed'
    }), 405


if __name__ == '__main__':
    # Run Flask app in development mode
    # Set debug=True for auto-reload and better error messages
    app.run(debug=True, host='127.0.0.1', port=5000)
