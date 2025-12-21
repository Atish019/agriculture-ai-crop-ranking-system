import numpy as np
import pickle
import time
from tensorflow.keras.models import load_model

class CropPredictor:
    def __init__(self):
        # Load trained artifacts (same as training)
        self.model = load_model("lstm_model/best_lstm_model.h5", compile=False)
        self.scaler = pickle.load(open("lstm_model/scaler.pkl", "rb"))
        self.le = pickle.load(open("lstm_model/label_encoder.pkl", "rb"))

    def predict(self, N, P, K, temperature, humidity, ph, rainfall, top_k=3):
        start = time.time()

        # 1️⃣ Create input array (SAME ORDER)
        input_data = np.array([[N, P, K, temperature, humidity, ph, rainfall]])

        # 2️⃣ Scale
        input_scaled = self.scaler.transform(input_data)

        # 3️⃣ Reshape for LSTM
        input_reshaped = input_scaled.reshape(1, 1, input_scaled.shape[1])

        # 4️⃣ Predict
        prediction = self.model.predict(input_reshaped, verbose=0)[0]

        # 5️⃣ Top-K crops
        top_indices = np.argsort(prediction)[-top_k:][::-1]
        top_probs = prediction[top_indices]

        results = []
        for idx, prob in zip(top_indices, top_probs):
            crop = self.le.inverse_transform([idx])[0]
            results.append({
                "crop": crop,
                "confidence": round(float(prob * 100), 2)
            })

        return results, (time.time() - start) * 1000

