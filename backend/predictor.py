import numpy as np
import pickle
import json
import time
import os
from tensorflow.keras.models import load_model


class CropPredictor:
    def __init__(self):
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        MODEL_DIR = os.path.join(BASE_DIR, "lstm_model")

        # ✅ LOAD SAVEDMODEL FOLDER
        self.model = load_model(MODEL_DIR, compile=False)

        self.scaler = pickle.load(open(os.path.join(MODEL_DIR, "scaler.pkl"), "rb"))
        self.encoder = pickle.load(open(os.path.join(MODEL_DIR, "label_encoder.pkl"), "rb"))
        self.feature_cols = json.load(open(os.path.join(MODEL_DIR, "feature_columns.json")))
        self.metrics = json.load(open(os.path.join(MODEL_DIR, "metrics.json")))

        self.accuracy = round(self.metrics["test_accuracy"] * 100, 2)

    def predict(self, data, top_k=3):
        start = time.time()

        X = np.array([[data[col] for col in self.feature_cols]])
        X = self.scaler.transform(X)
        X = X.reshape(1, 1, X.shape[1])

        probs = self.model.predict(X, verbose=0)[0]
        top_idx = probs.argsort()[-top_k:][::-1]
        crops = self.encoder.inverse_transform(top_idx)

        results = []
        for i, idx in enumerate(top_idx):
            results.append({
                "rank": i + 1,
                "crop": crops[i],
                "confidence": round(float(probs[idx] * 100), 2)
            })

        return results, (time.time() - start) * 1000
