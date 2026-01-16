# ⚡ Quick Start Guide

## 🚀 Get Running in 5 Minutes

### Terminal 1: Start Backend
```bash
cd f:\ML_Project\backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

**Expected**: Flask running on `http://127.0.0.1:5000`

---

### Terminal 2: Start Frontend

**Option A: Live Server (Recommended)**
1. Install "Live Server" extension in VS Code
2. Right-click `frontend/index.html`
3. Select "Open with Live Server"
4. Browser opens automatically

**Option B: Direct File**
1. Open `frontend/index.html` with your browser

---

## ✅ Test It

1. Backend running? Check `http://127.0.0.1:5000` in browser
2. Frontend loaded? Try entering "AAPL"
3. Click "Predict Price"
4. See results!

---

## 🆘 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "Cannot connect to backend" | Make sure Flask is running in Terminal 1 |
| Port 5000 in use | Kill process: `taskkill /PID <id> /F` |
| Module not found | Run `pip install -r requirements.txt` |
| Frontend doesn't load | Use Live Server or double-click index.html |
| Stock symbol error | Make sure symbol exists (AAPL, GOOGL, MSFT work) |

---

## 📊 Sample Stock Symbols

Try these: **AAPL**, **GOOGL**, **MSFT**, **TSLA**, **AMZN**, **META**

---

**See README.md for complete documentation**
