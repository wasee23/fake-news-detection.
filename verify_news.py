import feedparser
import joblib
import string
import os

def preprocess_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

print("Testing feedparser...")
rss_url = "http://feeds.bbci.co.uk/news/rss.xml"
try:
    feed = feedparser.parse(rss_url)
    # feedparser might not raise exception but return status
    if hasattr(feed, 'status'):
        print(f"Feed status: {feed.status}")
    
    if feed.entries:
        print(f"Fetched {len(feed.entries)} entries.")
        print(f"First entry: {feed.entries[0].title}")
    else:
        print("No entries found.")
except Exception as e:
    print(f"Feedparser error: {e}")

print("\nTesting model prediction...")
if os.path.exists('model.pkl') and os.path.exists('vectorizer.pkl'):
    try:
        model = joblib.load('model.pkl')
        vectorizer = joblib.load('vectorizer.pkl')
        
        if feed.entries:
            text = feed.entries[0].title
            processed = preprocess_text(text)
            vec = vectorizer.transform([processed])
            pred = model.predict(vec)[0]
            print(f"Prediction for '{text}': {pred}")
        else:
            print("Skipping prediction (no news).")
    except Exception as e:
        print(f"Model error: {e}")
else:
    print("Model files not found. Please run train.py first.")
