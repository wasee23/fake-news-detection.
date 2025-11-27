# Fake News Detection System - Viva Voce Questions & Answers 🎓

## 1. Project Overview

**Q: What is the main objective of your project?**
**A:** The objective is to build a multi-modal system that can detect fake news in text headlines, images, and videos using Machine Learning and Image Processing techniques.

**Q: What technologies and libraries did you use?**
**A:**
- **Language:** Python
- **UI Framework:** Streamlit
- **Machine Learning:** Scikit-learn (Logistic Regression, Naive Bayes)
- **NLP:** TF-IDF Vectorizer
- **Image/Video Processing:** OpenCV, PIL (Python Imaging Library)
- **Data Handling:** Pandas, NumPy

---

## 2. Text Detection Module

**Q: Which algorithm did you use for text classification and why?**
**A:** We implemented both **Logistic Regression** and **Multinomial Naive Bayes**.
- **Logistic Regression** is used because it works well for binary classification (Fake vs Real) and is easy to interpret.
- **Naive Bayes** is used because it is highly effective for text data and handles high-dimensional feature spaces well.
- The system compares both and selects the one with higher accuracy during training.

**Q: What is TF-IDF? Why did you use it?**
**A:** **TF-IDF** stands for **Term Frequency-Inverse Document Frequency**.
- It converts text into numerical vectors that the model can understand.
- It gives importance to unique words (like "aliens", "conspiracy") while downscaling common words (like "the", "is") that appear everywhere.

**Q: How did you preprocess the text?**
**A:**
1. Converted text to lowercase.
2. Removed punctuation.
3. (Optional) Removed stop words.

---

## 3. Image & Video Detection Module

**Q: How do you detect fake images in this project?**
**A:** We use **Error Level Analysis (ELA)**.
- ELA highlights differences in compression levels across an image.
- When an image is manipulated (e.g., something is pasted in), the pasted region often has a different compression error level than the background.
- High ELA scores suggest potential manipulation.

**Q: How does the video detection work?**
**A:**
- The video is treated as a sequence of images (frames).
- We extract frames at regular intervals (e.g., every 30th frame).
- We run the same **ELA** check on these frames.
- If a significant percentage of frames (e.g., >40%) show signs of manipulation, the video is flagged as a Deepfake/Fake.

**Q: Why didn't you use a deep learning model like CNN for images?**
**A:** For this mini-project, we focused on **heuristic analysis (ELA)** because training a robust CNN requires a massive dataset of real vs. fake images and significant computational power. ELA provides a good demonstration of forgery detection principles without needing heavy training.

**Q: What database did you use for this project?**
**A:** This project does not use a traditional database (like SQL or MongoDB) for storing user data.
- **Training Data:** We use a **CSV file** (`dataset.csv`) containing labeled news headlines (Fake/Real) to train the machine learning model.
- **Model Storage:** The trained model is saved as a serialized file (`model.pkl`) using the **Joblib** library, which acts as our persistent storage for the AI logic.

---

## 4. General & Future Scope

**Q: What are the limitations of your system?**
**A:**
- The text model relies on the vocabulary it was trained on; completely new words might confuse it.
- ELA is not perfect; it can be fooled by high-quality re-saving or compression.
- It currently doesn't check the *context* or *source* credibility of the news (e.g., checking if the URL is from a known fake site).

**Q: How can you improve this project in the future?**
**A:**
1. **Deep Learning:** Use BERT or RoBERTa for better text understanding (context awareness).
2. **CNNs/Transformers:** Use XceptionNet or EfficientNet for state-of-the-art Deepfake detection.
3. **Source Verification:** Integrate a web scraper to check if the news is reported by reputable sources (BBC, CNN, etc.).
