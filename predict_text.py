import joblib
import string
import os

# Define paths
MODEL_PATH = os.path.join("text_model", "model.pkl")
VECTORIZER_PATH = os.path.join("text_model", "vectorizer.pkl")

class TextFakeNewsDetector:
    def __init__(self):
        self.model = None
        self.vectorizer = None
        self.load_model()

    def load_model(self):
        try:
            if os.path.exists(MODEL_PATH) and os.path.exists(VECTORIZER_PATH):
                self.model = joblib.load(MODEL_PATH)
                self.vectorizer = joblib.load(VECTORIZER_PATH)
                print("Text model loaded successfully.")
            else:
                print(f"Error: Model files not found at {MODEL_PATH} or {VECTORIZER_PATH}")
        except Exception as e:
            print(f"Error loading text model: {e}")

    def preprocess_text(self, text):
        text = text.lower()
        text = text.translate(str.maketrans('', '', string.punctuation))
        return text

    def predict(self, text):
        if not self.model or not self.vectorizer:
            return "Model not loaded"
        
        processed_text = self.preprocess_text(text)
        vectorized_text = self.vectorizer.transform([processed_text])
        prediction = self.model.predict(vectorized_text)[0]
        return prediction

if __name__ == "__main__":
    detector = TextFakeNewsDetector()
    sample_text = "Breaking: Aliens have landed in Times Square!"
    print(f"Input: {sample_text}")
    print(f"Prediction: {detector.predict(sample_text)}")
