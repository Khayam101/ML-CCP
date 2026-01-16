"""
Machine Learning Model for Stock Price Prediction
This module contains the ML model for predicting next-day stock prices
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import MinMaxScaler
import yfinance as yf
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')


class StockPricePredictor:
    """
    A class to predict stock prices using Linear Regression
    
    Attributes:
        model (LinearRegression): The ML model for prediction
        scaler (MinMaxScaler): Scaler for normalizing data
        lookback_period (int): Number of days to use for training
    """
    
    def __init__(self, lookback_period=60):
        """
        Initialize the Stock Price Predictor
        
        Args:
            lookback_period (int): Number of previous days to use for training
        """
        self.model = LinearRegression()
        self.scaler = MinMaxScaler()
        self.lookback_period = lookback_period
        self.is_trained = False
        self.demo_mode = False  # Flag for demo mode
        
    def generate_demo_data(self, symbol):
        """
        Generate realistic demo stock data when API fails
        
        Args:
            symbol (str): Stock symbol
            
        Returns:
            pd.DataFrame: Demo stock data
        """
        # Base prices for different symbols
        base_prices = {
            'AAPL': 150.0,
            'GOOGL': 140.0,
            'MSFT': 370.0,
            'TSLA': 250.0,
            'AMZN': 170.0,
            'META': 350.0,
            'NVDA': 875.0,
            'JPM': 195.0
        }
        
        base_price = base_prices.get(symbol.upper(), 100.0)
        
        # Generate 365 days of realistic price data
        dates = pd.date_range(end=datetime.now(), periods=365, freq='D')
        
        # Create realistic price movement with trend and volatility
        np.random.seed(hash(symbol) % 2**32)
        daily_returns = np.random.normal(0.0005, 0.02, 365)  # Small daily volatility
        prices = base_price * np.exp(np.cumsum(daily_returns))
        
        data = pd.DataFrame({
            'Close': prices,
            'Date': dates
        }).set_index('Date')
        
        self.demo_mode = True
        return data
        
    def fetch_stock_data(self, symbol):
        """
        Fetch historical stock data from Yahoo Finance
        Falls back to demo data if API fails
        
        Args:
            symbol (str): Stock symbol (e.g., 'AAPL', 'GOOGL')
            
        Returns:
            pd.DataFrame: Historical stock data with 'Close' prices
        """
        try:
            # Try to fetch real data first
            end_date = datetime.now()
            start_date = end_date - timedelta(days=365)
            
            # Download stock data
            stock_data = yf.download(
                symbol, 
                start=start_date, 
                end=end_date, 
                progress=False,
                timeout=5
            )
            
            if stock_data is None or stock_data.empty or len(stock_data) < 30:
                # If real data fails, use demo data
                print(f"[INFO] Using demo data for {symbol} (API unavailable)")
                return self.generate_demo_data(symbol)
            
            if 'Close' not in stock_data.columns:
                print(f"[INFO] Using demo data for {symbol} (invalid format)")
                return self.generate_demo_data(symbol)
                
            return stock_data
            
        except Exception as e:
            print(f"[WARNING] Could not fetch real data for {symbol}: {str(e)}")
            print(f"[INFO] Switching to demo data for {symbol}")
            return self.generate_demo_data(symbol)
    
    def prepare_features(self, prices):
        """
        Prepare features for the ML model
        Creates sequences of past prices to predict the next price
        
        Args:
            prices (np.array): Array of historical prices
            
        Returns:
            tuple: (X, y) features and labels for training
        """
        # Normalize prices
        prices_scaled = self.scaler.fit_transform(prices.reshape(-1, 1))
        
        X = []
        y = []
        
        # Create sequences
        for i in range(len(prices_scaled) - self.lookback_period):
            X.append(prices_scaled[i:i + self.lookback_period].flatten())
            y.append(prices_scaled[i + self.lookback_period])
        
        return np.array(X), np.array(y).flatten()
    
    def train(self, symbol):
        """
        Train the ML model on historical stock data
        
        Args:
            symbol (str): Stock symbol to train on
            
        Returns:
            dict: Training results with model performance metrics
        """
        try:
            # Fetch historical data
            stock_data = self.fetch_stock_data(symbol)
            prices = stock_data['Close'].values
            
            # Prepare features
            X, y = self.prepare_features(prices)
            
            if len(X) < 10:
                raise Exception(f"Not enough data for {symbol}")
            
            # Train the model
            self.model.fit(X, y)
            self.is_trained = True
            
            # Calculate training score
            train_score = self.model.score(X, y)
            
            return {
                'status': 'success',
                'symbol': symbol,
                'train_score': float(train_score),
                'data_points': len(X),
                'last_price': float(prices[-1])
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'message': str(e)
            }
    
    def predict(self, symbol):
        """
        Predict the next-day stock price
        Automatically trains the model if not already trained
        
        Args:
            symbol (str): Stock symbol to predict
            
        Returns:
            dict: Prediction result with predicted price and current price
        """
        try:
            # Fetch historical data
            stock_data = self.fetch_stock_data(symbol)
            prices = stock_data['Close'].values
            
            if len(prices) < self.lookback_period:
                raise Exception(f"Not enough historical data for {symbol}")
            
            # Auto-train if not trained yet
            if not self.is_trained:
                print(f"[INFO] Training model on {symbol} data...")
                X, y = self.prepare_features(prices)
                if len(X) >= 10:
                    self.model.fit(X, y)
                    self.is_trained = True
            
            # Normalize all prices
            prices_scaled = self.scaler.fit_transform(prices.reshape(-1, 1))
            
            # Use the last lookback_period prices as features
            last_sequence = prices_scaled[-self.lookback_period:].flatten()
            last_sequence = last_sequence.reshape(1, -1)
            
            # Make prediction
            predicted_price_scaled = self.model.predict(last_sequence)[0]
            
            # Inverse transform to get actual price
            predicted_price = self.scaler.inverse_transform(
                predicted_price_scaled.reshape(-1, 1)
            )[0][0]
            
            current_price = float(prices[-1])
            price_change = predicted_price - current_price
            price_change_percent = (price_change / current_price) * 100
            
            return {
                'status': 'success',
                'symbol': symbol,
                'current_price': round(current_price, 2),
                'predicted_price': round(predicted_price, 2),
                'price_change': round(price_change, 2),
                'price_change_percent': round(price_change_percent, 2),
                'prediction_date': (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d'),
                'demo_mode': self.demo_mode
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'message': str(e)
            }


# Initialize global predictor instance
predictor = StockPricePredictor(lookback_period=60)
