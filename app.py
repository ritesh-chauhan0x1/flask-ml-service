# Flask ML Service Example (app.py)
from flask import Flask, request, jsonify
import numpy as np
import random

app = Flask(__name__)

# Dummy ML model: predicts if sum of features > threshold
THRESHOLD = 10

def dummy_predict(features):
    score = sum(features)
    return int(score > THRESHOLD)

@app.route('/')
def home():
    return '<h1>Flask ML Service</h1><p>Use /predict endpoint for ML inference.</p>'

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    features = data.get('features', [])
    if not isinstance(features, list) or not all(isinstance(x, (int, float)) for x in features):
        return jsonify({'error': 'Invalid input'}), 400
    prediction = dummy_predict(features)
    return jsonify({'prediction': prediction, 'input_sum': sum(features)})

@app.route('/random_predict', methods=['GET'])
def random_predict():
    features = [random.uniform(0, 10) for _ in range(5)]
    prediction = dummy_predict(features)
    return jsonify({'features': features, 'prediction': prediction})

@app.route('/stats', methods=['GET'])
def stats():
    # Simulate some stats
    arr = np.random.normal(5, 2, 100)
    return jsonify({
        'mean': float(np.mean(arr)),
        'std': float(np.std(arr)),
        'min': float(np.min(arr)),
        'max': float(np.max(arr))
    })

if __name__ == '__main__':
    app.run(debug=True)
