import streamlit as st
import os
from PIL import Image
import tempfile
from predict_text import TextFakeNewsDetector
from predict_image import detect_fake_image
from predict_video import detect_fake_video

# Initialize Text Model
text_detector = TextFakeNewsDetector()

st.set_page_config(page_title="Fake News Detection System", layout="wide")

st.title("🕵️‍♂️ Advanced Fake News Detection System")
st.markdown("### Detect Fake News in Text, Images, and Videos")

# Tabs for different modalities
tab1, tab2, tab3 = st.tabs(["📝 Text Analysis", "🖼️ Image Analysis", "🎥 Video Analysis"])

# --- TEXT ANALYSIS ---
with tab1:
    st.header("Text Fake News Detection")
    st.write("Enter a news headline to check if it's REAL or FAKE.")
    
    user_input = st.text_area("Enter news headline:", height=100)
    
    if st.button("Analyze Text"):
        if user_input:
            with st.spinner("Analyzing text..."):
                prediction = text_detector.predict(user_input)
                
            if prediction == "REAL":
                st.success(f"**Prediction: {prediction}**")
                st.balloons()
            else:
                st.error(f"**Prediction: {prediction}**")
        else:
            st.warning("Please enter some text.")

# --- IMAGE ANALYSIS ---
with tab2:
    st.header("Fake Image Detection")
    st.write("Upload an image to check for manipulation (ELA Analysis).")
    
    uploaded_image = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    
    if uploaded_image is not None:
        col1, col2 = st.columns(2)
        
        with col1:
            st.image(uploaded_image, caption='Uploaded Image', use_column_width=True)
            
        with col2:
            if st.button("Analyze Image"):
                with st.spinner("Analyzing image for forgery..."):
                    # Save uploaded file to temp
                    tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") 
                    tfile.write(uploaded_image.read())
                    tfile_path = tfile.name
                    tfile.close()
                    
                    result = detect_fake_image(tfile_path)
                    
                    # Clean up
                    os.remove(tfile_path)
                    
                    if result:
                        st.subheader("Analysis Results")
                        if "FAKE" in result["result"]:
                            st.error(f"**{result['result']}**")
                        else:
                            st.success(f"**{result['result']}**")
                            
                        st.metric("Confidence Score", f"{result['confidence']}%")
                        st.write(f"ELA Score: {result.get('ela_score', 'N/A')}")
                        st.info("Note: High ELA score indicates potential manipulation or high compression artifacts.")

# --- VIDEO ANALYSIS ---
with tab3:
    st.header("Deepfake Video Detection")
    st.write("Upload a video to check for deepfake artifacts.")
    
    uploaded_video = st.file_uploader("Choose a video...", type=["mp4", "avi", "mov"])
    
    if uploaded_video is not None:
        st.video(uploaded_video)
        
        if st.button("Analyze Video"):
            with st.spinner("Analyzing video frames... (This may take a moment)"):
                # Save uploaded file to temp
                tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") 
                tfile.write(uploaded_video.read())
                tfile_path = tfile.name
                tfile.close()
                
                result = detect_fake_video(tfile_path)
                
                # Clean up
                os.remove(tfile_path)
                
                if result:
                    st.subheader("Analysis Results")
                    if "FAKE" in result["result"]:
                        st.error(f"**{result['result']}**")
                    else:
                        st.success(f"**{result['result']}**")
                        
                    st.metric("Confidence Score", f"{result['confidence']}%")
                    st.write(f"Details: {result.get('details', 'N/A')}")

st.sidebar.info("This system uses Machine Learning (Logistic Regression/Naive Bayes) for text, and Error Level Analysis (ELA) for image/video forgery detection.")
