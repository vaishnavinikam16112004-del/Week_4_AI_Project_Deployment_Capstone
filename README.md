# Week 4: AI Project Deployment & Capstone
## House Price Prediction Web App (Flask + Machine Learning)

An end-to-end ML project that estimates a house price in lakh using area, bedrooms, bathrooms, property age, and location.

### Features
- CSV dataset and data preprocessing
- Random Forest Regression training
- Train/test split and evaluation (MAE, RMSE, R²)
- Scikit-learn preprocessing + model saved with Joblib
- Flask web interface, JSON prediction API, and health endpoint
- Documentation and capstone presentation outline

### Requirements
Python 3.10–3.12 recommended. Install Python and VS Code. During setup, keep the option to add Python to PATH enabled.

### Run locally (Windows / VS Code)
1. Extract the ZIP file.
2. Open the extracted `Week4_AI_Project_Deployment_Capstone` folder in VS Code.
3. Open Terminal → New Terminal.
4. Create a virtual environment:
   ```powershell
   py -3.11 -m venv .venv
   ```
   If Python 3.11 is not installed, use `python -m venv .venv`.
5. Activate it:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   If PowerShell blocks activation, run this once in the current terminal:
   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```
6. Install dependencies:
   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```
7. Train and save the model:
   ```powershell
   python train_model.py
   ```
   The metrics will print in the terminal and the trained model will be saved in `models/`.
8. Start the Flask app:
   ```powershell
   python app.py
   ```
9. Open in browser: **http://127.0.0.1:5000**
10. To stop the server, press `Ctrl+C` in the terminal.

### API endpoints
- `GET /` — Web prediction form
- `GET /health` — Health check
- `POST /predict` — Prediction endpoint

Example JSON request:
```json
{
  "area_sqft": 1200,
  "bedrooms": 2,
  "bathrooms": 2,
  "age_years": 5,
  "location": "Central"
}
```
Send it to `http://127.0.0.1:5000/predict` with `Content-Type: application/json`.

Example using PowerShell:
```powershell
$body = @{
  area_sqft = 1200
  bedrooms = 2
  bathrooms = 2
  age_years = 5
  location = "Central"
} | ConvertTo-Json
Invoke-RestMethod -Uri http://127.0.0.1:5000/predict -Method Post -ContentType "application/json" -Body $body
```

### Dataset
`data/house_prices.csv` is a small, generated sample dataset for educational/demo use. It is not real estate market data. For real-world use, replace it with verified local data and retrain.

### Deployment
This app is ready to run locally. For hosting, use a Python-compatible platform such as Render:
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app` (add `gunicorn` to requirements for production)
- Ensure the model file is generated during build or included in the repository.
For a public deployment, turn off Flask debug mode and add validation/security appropriate to the service.

### Capstone workflow
Data → preprocessing → train/test split → model training → evaluation → Joblib serialization → Flask API → browser interface.
