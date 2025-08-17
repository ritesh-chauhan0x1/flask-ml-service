# Flask ML Service

A Flask app template for serving ML predictions and statistics.

## Features
- REST endpoint `/predict` for ML inference
- `/random_predict` for random input demo
- `/stats` for simulated statistics
- HTML home page
- Dummy ML logic for demonstration

## Usage
Install requirements and run:
```
pip install flask numpy
python app.py
```

## Endpoints
- `POST /predict` with JSON `{ "features": [1,2,3,4,5] }`
- `GET /random_predict` returns random features and prediction
- `GET /stats` returns simulated stats

This is a minimal demonstration. Replace `dummy_predict` with your real ML model.
