from flask import Flask, request, jsonify, render_template
import numpy as np
from data import load_data
from ml_model import train_models

app = Flask(
    __name__,
    template_folder="../frontend/templates",
    static_folder="../frontend/static"
)

# Load CSV & train models
data = load_data()
nb_model, lr_model, svm_model, preprocessor = train_models(data)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    d = request.json

    # Features in same order as preprocessor expects
    features = np.array([[
        d.get('Transaction ID', ''),
        d.get('Type of Card', ''),
        d.get('Entry Mode', ''),
        d.get('Type of Transaction', ''),
        d.get('Merchant Group', ''),
        d.get('Country of Transaction', ''),
        d.get('Shipping Address', ''),
        d.get('Country of Residence', ''),
        d.get('Gender', ''),
        d.get('Bank', ''),
        float(d.get('Amount', 0)),
        float(d.get('Time', 0)),
        float(d.get('Age', 0))
    ]])

    features_processed = preprocessor.transform(features)

    model_choice = d.get('model', 'nb')
    X_final = features_processed.toarray() if hasattr(features_processed, "toarray") else features_processed

    if model_choice == 'nb':
        pred = nb_model.predict(X_final)[0]
    elif model_choice == 'lr':
        pred = lr_model.predict(features_processed)[0]
    else:
        pred = svm_model.predict(features_processed)[0]

    return jsonify({
        "result": "Fraud Transaction 🚨" if pred == 1 else "Legit Transaction ✅"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
