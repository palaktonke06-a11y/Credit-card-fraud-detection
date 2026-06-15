import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from flask import Flask, request, jsonify
from flask_cors import CORS

# 1. Model Train Karein (Pandas/NumPy)
np.random.seed(42)
normal_tx = np.random.normal(loc=800, scale=400, size=800)     
fraud_tx = np.random.normal(loc=7500, scale=1500, size=200)    
amounts = np.concatenate([normal_tx, fraud_tx])
labels = np.concatenate([np.zeros(800), np.ones(200)]) 

df = pd.DataFrame({'amount': amounts, 'label': labels})
X = df[['amount']]
y = df['label']
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# 2. Flask Setup
app = Flask(__name__)
CORS(app) 

@app.route('/predict_bulk', methods=['POST'])
def predict_bulk():
    data = request.json
    raw_amounts = data.get('amounts', [])
    if not raw_amounts:
        return jsonify({'error': 'No data provided'}), 400
        
    input_data = np.array(raw_amounts).reshape(-1, 1)
    predictions = model.predict(input_data)
    probabilities = model.predict_proba(input_data)[:, 1] * 100
    
    response_data = []
    for amt, pred, prob in zip(raw_amounts, predictions, probabilities):
        is_fraud = int(pred) == 1
        response_data.append({
            'amount': amt,
            'prediction': 'Fraudulent' if is_fraud else 'Genuine',
            'probability': round(prob, 2),
            'reason': f"ML_CONFIDENCE_{round(prob,1)}%: Pattern flags high-risk deviation." if is_fraud 
                      else "ML_PASSED: Pattern fits standard profile."
        })
    return jsonify(response_data)