# AI-Powered Supply Chain Risk Prediction & Inventory Optimization System

Complete end-to-end full-stack application for forecasting inventory demand, predicting supply-chain risk, detecting anomalies, generating optimization recommendations, and simulating operational disruption scenarios.

## Features Covered
- Product-wise, warehouse-wise, regional and seasonal demand forecasting
- Forecast horizons: next 7, 30 and 90 days
- Risk alerts: stockout, supplier delays, overstock, delivery bottlenecks, high-demand spikes
- Inventory optimization: reorder quantity, safety stock, redistribution and restocking recommendations
- Operational anomaly detection with Isolation Forest
- Scenario simulation: supplier failure, seasonal demand, shipping delay, warehouse shutdown and fuel cost increase
- Modular backend ML pipeline: forecasting, risk prediction, optimization, simulation, analytics, preprocessing
- Dataset upload and validation for CSV/XLSX
- Non-blocking background training job endpoint
- Model version metadata in database
- Advanced React dashboard with rounded red/yellow/blue/brown/black/white UI
- Interactive charts, filters, alert panel, anomaly panel and PDF export
- Docker and docker-compose support

## Dataset Columns
`date, product_id, warehouse_id, region, historical_sales, seasonal_indicator, promotion, holiday, supplier_lead_time, stock_level, supplier_id, unit_price, delivery_delay_days, operational_cost`

## Backend Run
```powershell
cd backend
py -3.11 -m venv venv
venv\Scriptsctivate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```
Swagger API: http://127.0.0.1:8000/docs

## Frontend Run
```powershell
cd frontend
npm install
npm run dev
```
Frontend: http://localhost:5173

## Docker Run
```powershell
docker compose up --build
```

## Main APIs
- `POST /api/upload` dataset upload
- `POST /api/train` start background ML pipeline
- `POST /api/forecast` generate demand forecast
- `GET /api/risks` supply-chain risk alerts
- `GET /api/recommendations` inventory optimization suggestions
- `GET /api/anomalies` operational anomalies
- `POST /api/simulate` scenario simulation
- `GET /api/analytics` dashboard data
- `GET /api/export/pdf` PDF report

## Forecasting Methodology
The forecasting module uses Random Forest Regression with date index, weekday, month, promotion, holiday, supplier lead time and stock-level features. The design is modular, so Prophet, ARIMA, XGBoost or LSTM can be added later in `backend/app/services/ml/forecasting.py`.

## Risk Scoring Logic
Risk score combines days of stock coverage, average sales velocity, lead time, delivery delays and stock level. The system generates human-readable alerts such as stockout warnings and supplier delay probability.

## Optimization Strategy
Safety stock is calculated from demand velocity and supplier lead time. Reorder quantity uses reorder-point logic. Overstocked warehouses receive redistribution suggestions.

## Architecture
React dashboard → FastAPI APIs → SQLite database + uploaded datasets → modular ML services → alerts, forecasts, reports and recommendations.
