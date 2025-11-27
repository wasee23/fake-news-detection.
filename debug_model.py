import joblib
import numpy as np

try:
    model = joblib.load('model.pkl')
    vectorizer = joblib.load('vectorizer.pkl')
    
    print(f"Vocabulary size: {len(vectorizer.vocabulary_)}")
    
    # Test with nonsense text (should be unknown)
    text = "aksjdhf kajsdhf"
    processed = text.lower() # simplified preprocessing
    vec = vectorizer.transform([processed])
    
    print(f"Input: '{text}'")
    print(f"Non-zero elements: {vec.nnz}")
    
    if vec.nnz == 0:
        print("Result: WARNING (Unknown words)")
    else:
        pred = model.predict(vec)[0]
        print(f"Result: Prediction {pred}")

    # Test with known text (should be predicted)
    text_known = "government tax cuts"
    vec_known = vectorizer.transform([text_known])
    print(f"\nInput: '{text_known}'")
    print(f"Non-zero elements: {vec_known.nnz}")
    
    if vec_known.nnz == 0:
        print("Result: WARNING (Unknown words)")
    else:
        pred_known = model.predict(vec_known)[0]
        print(f"Result: Prediction {pred_known}")

except Exception as e:
    print(f"Error: {e}")
