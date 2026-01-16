# 📈 Stock Rate Prediction - Machine Learning Project

A complete **full-stack machine learning project** that predicts stock prices using Linear Regression. Built with Python Flask backend and HTML/CSS/JavaScript frontend.

**Perfect for**: University ML final projects, portfolio, and learning purposes.

---

## 🎯 Project Overview

### What This Project Does:
- Fetches real-time stock data from Yahoo Finance
- Trains a Linear Regression ML model on historical price data
- Predicts the next-day stock price
- Provides a beautiful web interface to interact with predictions

### Tech Stack:
- **Backend**: Python, Flask, scikit-learn, yfinance
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Machine Learning**: Linear Regression Model
- **Data Source**: Yahoo Finance API

---

## 📁 Project Structure

```
ML_Project/
│
├── backend/                    # Backend Flask API
│   ├── app.py                 # Main Flask application
│   ├── model.py               # ML model and prediction logic
│   └── requirements.txt        # Python dependencies
│
├── frontend/                   # Frontend Web Interface
│   ├── index.html             # Main HTML structure
│   ├── style.css              # Styling and animations
│   ├── script.js              # Frontend logic & API calls
│
└── README.md                   # Project documentation (this file)
```

---

## 🚀 Quick Start Guide

### Prerequisites:
- **Python 3.8+** installed on your system
- **pip** (Python package manager)
- A modern web browser (Chrome, Firefox, Edge, Safari)
- **VS Code** (recommended) or any code editor

---

## 📝 Step-by-Step Setup Instructions

### Step 1: Open Project in VS Code

1. Open VS Code
2. Go to **File** → **Open Folder**
3. Select the `f:\ML_Project` folder
4. Wait for VS Code to load the project

---

### Step 2: Install Backend Dependencies

Open a terminal in VS Code and run:

```bash
# Navigate to backend folder
cd backend

# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate

# Install required packages
pip install -r requirements.txt
```

**What gets installed:**
- Flask (Web framework)
- Flask-CORS (Enable cross-origin requests)
- numpy (Numerical computing)
- pandas (Data manipulation)
- scikit-learn (ML library)
- yfinance (Stock data fetching)

---

### Step 3: Run the Backend Server

In the same terminal (with virtual environment activated), run:

```bash
python app.py
```

**Expected Output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

✅ Backend is now running! Keep this terminal open.

---

### Step 4: Open Frontend in Browser

**Option 1: Using VS Code Live Server (Recommended)**

1. Install "Live Server" extension in VS Code (search for it in Extensions)
2. Right-click on `frontend/index.html`
3. Click "Open with Live Server"
4. Your browser will automatically open the app

**Option 2: Manual Browser Open**

1. Open a file explorer
2. Navigate to `frontend/` folder
3. Double-click `index.html`
4. Or manually go to `file:///f:/ML_Project/frontend/index.html` in your browser

---

## 🎮 How to Use the Application

1. **Enter a stock symbol** (e.g., AAPL, GOOGL, MSFT)
2. **Click "Predict Price"** or press Enter
3. **View the results:**
   - Current stock price
   - Predicted next-day price
   - Price change (absolute)
   - Percentage change
   - Prediction date

### Sample Stock Symbols to Try:
- **AAPL** - Apple Inc.
- **GOOGL** - Google/Alphabet
- **MSFT** - Microsoft
- **TSLA** - Tesla
- **AMZN** - Amazon
- **META** - Meta Platforms
- **NVDA** - NVIDIA
- **JPM** - JPMorgan Chase

---

## 🔧 API Endpoints

### 1. Predict Stock Price
**Endpoint:** `POST /predict`

**Request:**
```json
{
  "symbol": "AAPL"
}
```

**Response (Success):**
```json
{
  "status": "success",
  "symbol": "AAPL",
  "current_price": 150.25,
  "predicted_price": 152.75,
  "price_change": 2.50,
  "price_change_percent": 1.66,
  "prediction_date": "2026-01-17"
}
```

**Response (Error):**
```json
{
  "status": "error",
  "message": "Invalid stock symbol: XYZ"
}
```

### 2. Train the Model
**Endpoint:** `POST /train`

**Request:**
```json
{
  "symbol": "AAPL"
}
```

**Response:**
```json
{
  "status": "success",
  "symbol": "AAPL",
  "train_score": 0.95,
  "data_points": 250,
  "last_price": 150.25
}
```

### 3. Health Check
**Endpoint:** `GET /health`

**Response:**
```json
{
  "status": "healthy",
  "api": "Stock Price Prediction API",
  "model_trained": false
}
```

### 4. Home
**Endpoint:** `GET /`

**Response:**
```json
{
  "message": "Stock Price Prediction API",
  "version": "1.0",
  "status": "running"
}
```

---

## 🧠 How the ML Model Works

### Algorithm: Linear Regression

1. **Data Collection**: Fetches 1 year of historical stock data
2. **Feature Engineering**: Uses last 60 days of prices as features
3. **Training**: Trains Linear Regression model on historical patterns
4. **Prediction**: Uses the last 60 days to predict the next day's price
5. **Normalization**: Uses MinMaxScaler to normalize prices for better accuracy

### Model Parameters:
- **Lookback Period**: 60 days
- **Training Data**: Last 365 days
- **Model Type**: scikit-learn LinearRegression
- **Scaling**: MinMaxScaler normalization

### Accuracy Considerations:
- Real stock markets are influenced by many factors (news, events, etc.)
- This is a **simplified educational model**
- Accuracy improves with more data and better features
- **NOT suitable for actual investment decisions**

---

## 🐛 Troubleshooting

### Problem: "Cannot connect to backend"
**Solution:**
- Make sure Flask server is running (`python app.py` in backend folder)
- Check that it's running on `http://127.0.0.1:5000`
- Ensure no firewall is blocking port 5000

### Problem: "Invalid stock symbol"
**Solution:**
- Use valid stock tickers (AAPL, GOOGL, MSFT, etc.)
- Make sure symbol exists on Yahoo Finance
- Symbols should be 1-5 letters, uppercase

### Problem: "Not enough historical data"
**Solution:**
- The stock symbol might be very new
- Try another symbol
- Make sure you have internet connection for yFinance

### Problem: Frontend loads but predictions don't work
**Solution:**
- Open browser's Developer Console (F12)
- Check for CORS errors
- Make sure backend is running
- Check that API URL is correct in `script.js`

### Problem: Port 5000 already in use
**Solution:**
```bash
# On Windows (PowerShell):
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# On macOS/Linux:
lsof -ti:5000 | xargs kill -9
```

---

## 📊 Project Features

### Frontend Features:
✅ Beautiful gradient UI design
✅ Real-time stock price prediction
✅ Quick sample buttons for popular stocks
✅ Color-coded results (green for increase, red for decrease)
✅ Responsive design (works on mobile too)
✅ Loading indicators and error handling
✅ Smooth animations and transitions
✅ Keyboard support (Enter key to predict)

### Backend Features:
✅ REST API with proper error handling
✅ CORS enabled for frontend communication
✅ Input validation
✅ Logging for debugging
✅ Clean, documented code
✅ Modular design (model.py and app.py separated)
✅ Exception handling for missing symbols
✅ Real-time data fetching from Yahoo Finance

---

## 🔐 Important Disclaimers

⚠️ **This project is for educational purposes only.**

- The ML model is a simplified linear regression model
- Real stock markets are influenced by countless factors
- This prediction model should NOT be used for actual investment decisions
- Past performance does not guarantee future results
- Use at your own risk

---

## 💡 How to Improve This Project

### Beginner Level:
1. Add more technical indicators (Moving Average, RSI)
2. Display price trends over time with charts
3. Add stock information (company name, sector)
4. Store prediction history

### Intermediate Level:
1. Use advanced ML models (LSTM, XGBoost)
2. Add multiple features (volume, volatility)
3. Implement model persistence (save/load trained models)
4. Add backtesting functionality
5. Create user authentication

### Advanced Level:
1. Deploy on cloud (AWS, Azure, Heroku)
2. Use deep learning models (Neural Networks)
3. Implement real-time data streaming
4. Add ensemble methods (Random Forest, Gradient Boosting)
5. Create REST API documentation (Swagger)
6. Implement database for historical predictions
7. Add CI/CD pipeline

---

## 📚 Learning Resources

### Machine Learning:
- [scikit-learn Documentation](https://scikit-learn.org/)
- [Linear Regression Explained](https://en.wikipedia.org/wiki/Linear_regression)
- [Kaggle ML Courses](https://www.kaggle.com/learn)

### Web Development:
- [Flask Documentation](https://flask.palletsprojects.com/)
- [MDN Web Docs](https://developer.mozilla.org/)
- [JavaScript Tutorial](https://www.w3schools.com/js/)

### Stock Market Data:
- [yFinance Documentation](https://yfinance.readthedocs.io/)
- [Yahoo Finance](https://finance.yahoo.com/)

---

## 🎓 University Project Checklist

Use this checklist if submitting as a university project:

- ✅ **Documentation**: README.md with setup and explanation
- ✅ **Code Quality**: Clean, well-commented code
- ✅ **Project Structure**: Organized folder structure
- ✅ **Requirements**: requirements.txt for easy setup
- ✅ **Functionality**: Working prediction system
- ✅ **UI/UX**: Professional and user-friendly interface
- ✅ **Error Handling**: Proper error messages and validation
- ✅ **Scalability**: Modular design for easy expansion
- ✅ **Testing**: Try multiple stock symbols
- ✅ **Deployment**: Runs in VS Code without issues

---

## 👨‍💻 Code Structure Explanation

### Backend (`app.py`):
```python
@app.route('/predict', methods=['POST'])  # API endpoint for predictions
def predict():
    # 1. Get stock symbol from request
    # 2. Validate input
    # 3. Call predictor.predict(symbol)
    # 4. Return JSON response
```

### Backend (`model.py`):
```python
class StockPricePredictor:
    def fetch_stock_data(symbol)      # Get data from Yahoo Finance
    def prepare_features(prices)      # Create ML features
    def train(symbol)                 # Train the model
    def predict(symbol)               # Make predictions
```

### Frontend (`script.js`):
```javascript
performPrediction(symbol)    // Call backend API
displayResults(data)         // Show results on UI
updateElementColor(el, val)  // Color code results
```

---

## 🤝 Contributing & Modifications

Feel free to:
- Modify the ML model
- Add new features
- Improve the UI
- Add more endpoints
- Experiment with different algorithms

---

## 📞 Support

If you encounter any issues:
1. Check the **Troubleshooting** section above
2. Review the error messages in browser console (F12)
3. Check Flask terminal for backend errors
4. Verify all dependencies are installed correctly
5. Ensure internet connection for yFinance

---

## 📄 License

This project is free to use for educational and learning purposes.

---

## 🎉 Conclusion

You now have a complete, working Stock Price Prediction ML project that you can:
- ✅ Run immediately in VS Code
- ✅ Customize and expand
- ✅ Use for university projects
- ✅ Deploy to production
- ✅ Learn from and improve

**Good luck! Happy coding! 🚀**

---

**Last Updated**: January 2026
**Version**: 1.0
**Status**: Ready for Production ✅
