# Fake News Detection System 🕵️‍♂️

An advanced AI-powered system to detect fake news in **Text**, **Images**, and **Videos**.

## Features
- **Text Detection**: Uses Logistic Regression/Naive Bayes with TF-IDF to classify news headlines as REAL or FAKE.
- **Image Detection**: Uses Error Level Analysis (ELA) to detect potential manipulation in images.
- **Video Detection**: Analyzes video frames for deepfake artifacts using frame-by-frame ELA.
- **User Interface**: Clean and modern Streamlit web application.

## Project Structure
```
/text_model/    # Contains trained text models and dataset
/image_model/   # (Placeholder for future CNN models)
/video_model/   # (Placeholder for future video models)
app.py          # Main Streamlit Application
predict_text.py # Text prediction logic
predict_image.py# Image prediction logic (ELA)
predict_video.py# Video prediction logic
requirements.txt# Python dependencies
```

## Installation

1. **Clone the repository** (if applicable) or download the files.
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Run the Streamlit App**:
   ```bash
   streamlit run app.py
   ```
2. **Navigate the Tabs**:
   - **Text**: Enter a headline to check credibility.
   - **Image**: Upload an image to check for forgery.
   - **Video**: Upload a video to scan for deepfakes.

## Tech Stack
- **Python**
- **Streamlit** (UI)
- **Scikit-learn** (Text Model)
- **OpenCV & PIL** (Image/Video Analysis)

## Note
This is a 2nd-year AI-DS mini project. The image and video detection modules use heuristic analysis (ELA) suitable for demonstration purposes. For production-grade detection, deep learning models (like XceptionNet) would be required.
