# Stock Rate Prediction – Final Report

Author: <Your Name>

Date: January 16, 2026

Version: 1.0

---

## Abstract
This project delivers an end-to-end, beginner-friendly stock price prediction system suitable for a university ML final project. It integrates a Python Flask backend with a Linear Regression model and a clean HTML/CSS/JavaScript frontend. The system fetches historical prices using Yahoo Finance via yFinance and predicts the next day’s closing price. To ensure robust demos, the backend includes an automatic training flow and a synthetic “demo mode” fallback when yFinance data is unavailable.

---

## Objectives
- Build a clear, modular ML system for next-day stock price prediction.
- Expose predictions over a REST API using Flask.
- Provide an intuitive web UI for entering a stock symbol and viewing predictions.
- Keep setup simple and suitable for classroom evaluation and demos.

---

## Scope
- Predictions use a simple Linear Regression model trained on past closing prices.
- Historical data source: Yahoo Finance (via yFinance). If unavailable, the system switches to synthetic demo data to remain functional.
- Frontend communicates with the backend using Fetch API.

Out of scope for this version:
- Trading strategies or financial advice.
- Complex multi-feature or deep learning models.
- Persistence layers (DB) or production deployment hardening.

---

## Repository Structure
- Backend
  - [backend/app.py](../backend/app.py) – Flask application and API routes
  - [backend/model.py](../backend/model.py) – Model class, data fetching, training, prediction, demo mode
  - [backend/requirements.txt](../backend/requirements.txt) – Python dependencies
- Frontend
  - [frontend/index.html](../frontend/index.html) – Main UI
  - [frontend/style.css](../frontend/style.css) – Styling and responsive layout
  - [frontend/script.js](../frontend/script.js) – Client logic and API calls
- Documentation
  - [docs/Final_Report.md](Final_Report.md) – This report
- Root
  - [README.md](../README.md) – Full setup guide and documentation
  - [QUICKSTART.md](../QUICKSTART.md) – 5-minute startup instructions

---

## System Overview
```
[Frontend (HTML/CSS/JS)]  →  [Flask API /predict, /train, /health]
                                 ↓
                       [StockPricePredictor (Linear Regression)]
                                 ↓
                 [yFinance historical data]  ⇄  [Demo Data Generator]
```

- The user enters a stock symbol (e.g., AAPL) in the frontend.
- The frontend calls `POST /predict` with the symbol.
- The backend fetches data via yFinance, trains if needed, and predicts the next-day close.
- If data is unavailable, backend generates realistic synthetic series (demo mode) and continues.

---

## Data Ingestion
- Source: Yahoo Finance through yFinance’s `download()` API.
- Horizon: Up to 365 days of historical daily closing prices.
- Robustness: If the API returns empty or malformed data, the system auto-switches to a seeded synthetic generator that simulates realistic price paths with drift and volatility. The API response includes `demo_mode: true` when demo data is used.

---

## Methodology
### Feature Engineering
- Use a sliding window of the past $N=60$ closing prices as the feature vector $X_t = [p_{t-59}, …, p_t]$.
- The target $y_t$ is the next day’s closing price $p_{t+1}$.

### Scaling
- Apply MinMax scaling to stabilize regression:  
  $x' = \dfrac{x - x_{min}}{x_{max} - x_{min}}$.

### Model
- Algorithm: scikit-learn Linear Regression.
- Objective: Minimize squared error, $\min_\beta \lVert y - X\beta \rVert^2$.
- Solution: $\hat{\beta} = (X^TX)^{-1}X^Ty$ (conceptually; scikit-learn handles computation).

### Training Strategy
- The backend trains on the historical series (post-scaling) using windows of length 60.
- Auto-training: If a prediction is requested before any training, the backend trains immediately using the fetched series.

### Prediction Flow
1. Fetch prices (yFinance or demo).
2. Ensure at least 60 values are available.
3. If not trained, train on rolling windows.
4. Scale full series and prepare the last 60-day window.
5. Predict the next day’s scaled price and inverse-transform to nominal price.

---

## Backend Architecture
- Framework: Flask
- CORS: Enabled to allow the static frontend to call the API
- Key Components:
  - `StockPricePredictor` in [backend/model.py](../backend/model.py)
    - `fetch_stock_data(symbol)` – yFinance fetch + demo fallback
    - `prepare_features(prices)` – creates (X, y) from sliding windows
    - `train(symbol)` – trains model and returns metrics
    - `predict(symbol)` – auto-trains if needed; returns JSON with prices, deltas, and `demo_mode`
  - Routes in [backend/app.py](../backend/app.py)
    - `GET /` – API banner/status
    - `GET /health` – liveness plus `model_trained`
    - `POST /train` – explicit training for a symbol
    - `POST /predict` – prediction endpoint used by the frontend

---

## API Specification
### `GET /`
- Response: `{"message":"Stock Price Prediction API","version":"1.0","status":"running"}`

### `GET /health`
- Response: `{"status":"healthy","api":"Stock Price Prediction API","model_trained": <bool>}`

### `POST /train`
- Request: `{ "symbol": "AAPL" }`
- Response: `{ "status":"success","symbol":"AAPL","train_score": <float>,"data_points": <int>,"last_price": <float> }`

### `POST /predict`
- Request: `{ "symbol": "AAPL" }`
- Response (success):
```
{
  "status": "success",
  "symbol": "AAPL",
  "current_price": 150.25,
  "predicted_price": 152.75,
  "price_change": 2.50,
  "price_change_percent": 1.66,
  "prediction_date": "YYYY-MM-DD",
  "demo_mode": false
}
```
- Response (error): `{ "status": "error", "message": "..." }`

---

## Frontend Overview
- Files: [frontend/index.html](../frontend/index.html), [frontend/style.css](../frontend/style.css), [frontend/script.js](../frontend/script.js)
- UI/UX:
  - Input for symbol, predict button, sample ticker buttons (AAPL, GOOGL, MSFT, TSLA, AMZN, META)
  - Results cards: current price, predicted price, absolute and percentage changes, prediction date
  - Color-coded deltas (green up, red down), responsive layout, loading and error states
  - Status banner shows “(Demo Data)” when fallback data is used

---

## Setup & Execution (Windows)
### Backend
```powershell
cd f:\ML_Project\backend
# Prefer the Python launcher if python isn’t on PATH
py -m venv venv   # or: python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```
Backend runs at: http://127.0.0.1:5000

### Frontend
- Recommended: VS Code Live Server → open [frontend/index.html](../frontend/index.html)
- Alternative: Open the file directly in a browser

### Quick Test
- Visit `http://127.0.0.1:5000` to verify backend
- In the UI, enter `AAPL` and click Predict

---

## Results & Validation
- The model outputs: current price, predicted price, absolute and percentage deltas, and date.
- A training score (`train_score`) is returned by `/train`. Because actual prices change daily, metrics vary; perform optional offline evaluation if needed:
  - Split the latest N days into train/test (e.g., last 30 days as test)
  - Compute RMSE/MAE using predictions from the model vs. actuals
- For classroom demos, use `AAPL`, `MSFT`, `GOOGL`, `TSLA`, `AMZN`, `META`. If yFinance is down, demo mode will engage automatically.

---

## Security & Ethics
- CORS enabled for local UI access; no authentication included (educational scope).
- Ethical use: The app is for learning; not investment advice. Predictions are inherently uncertain and based on historical prices only.

---

## Limitations
- Single-feature Linear Regression (price-only) lacks market context (news, macro, volume, etc.).
- No persistence; models are in-memory per run.
- No production-grade deployment stack in this version.

---

## Future Work
- Features: Add technical indicators (SMA/EMA, RSI, MACD), volatility, and volume.
- Models: Try LSTM/GRU, XGBoost, Random Forest, or ensembles.
- Persistence: Save models and prediction history (SQLite/PostgreSQL).
- Backtesting: Rolling-window evaluation with MAE/RMSE and visualizations.
- API Docs: Swagger/OpenAPI and stronger request validation.
- Deployment: Docker + gunicorn/Nginx, CI/CD pipeline.

---

## References
- scikit-learn: https://scikit-learn.org/
- Flask: https://flask.palletsprojects.com/
- yFinance: https://pypi.org/project/yfinance/
- Yahoo Finance: https://finance.yahoo.com/
- Linear Regression (overview): https://en.wikipedia.org/wiki/Linear_regression

---

## Appendix A – Example cURL Calls
```bash
# Health
curl http://127.0.0.1:5000/health

# Predict
curl -X POST -H "Content-Type: application/json" \
  -d '{"symbol":"AAPL"}' http://127.0.0.1:5000/predict

# Train
curl -X POST -H "Content-Type: application/json" \
  -d '{"symbol":"AAPL"}' http://127.0.0.1:5000/train
```

---

## Appendix B – Exporting This Report to PDF
### Option 1: VS Code Markdown PDF Extension
1. Install the “Markdown PDF” extension.
2. Open this file: [docs/Final_Report.md](Final_Report.md).
3. Press Ctrl+Shift+P → “Markdown PDF: Export (pdf)”.

### Option 2: Browser Print to PDF
1. Open the Markdown preview in VS Code (Ctrl+Shift+V).
2. Right-click the preview → “Open in Browser”.
3. Use the browser’s Print → Save as PDF.

### Option 3: Pandoc (if installed)
```bash
cd f:\ML_Project
pandoc -s -o Final_Report.pdf docs/Final_Report.md
```
