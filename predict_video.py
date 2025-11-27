import cv2
import numpy as np
import os
from predict_image import detect_fake_image

def detect_fake_video(video_path):
    """
    Analyzes a video for potential forgery by checking frames.
    """
    if not os.path.exists(video_path):
        return {"result": "Error", "confidence": 0.0, "details": "File not found"}

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return {"result": "Error", "confidence": 0.0, "details": "Could not open video"}

    frame_count = 0
    fake_frames = 0
    total_frames_analyzed = 0
    
    # Analyze every 30th frame (approx 1 per second for 30fps)
    frame_skip = 30
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        if frame_count % frame_skip == 0:
            # Save frame temporarily
            temp_frame_path = f"temp_frame_{frame_count}.jpg"
            cv2.imwrite(temp_frame_path, frame)
            
            # Analyze frame
            result = detect_fake_image(temp_frame_path)
            if result and "FAKE" in result["result"]:
                fake_frames += 1
            
            total_frames_analyzed += 1
            
            # Clean up
            if os.path.exists(temp_frame_path):
                os.remove(temp_frame_path)
                
        frame_count += 1

    cap.release()

    if total_frames_analyzed == 0:
        return {"result": "Error", "confidence": 0.0, "details": "No frames analyzed"}

    fake_ratio = fake_frames / total_frames_analyzed
    
    if fake_ratio > 0.4: # If more than 40% of analyzed frames are suspicious
        return {
            "result": "FAKE VIDEO (Deepfake Detected)",
            "confidence": round(fake_ratio * 100, 2),
            "details": f"{fake_frames}/{total_frames_analyzed} frames suspicious"
        }
    else:
        return {
            "result": "REAL VIDEO",
            "confidence": round((1.0 - fake_ratio) * 100, 2),
            "details": f"{fake_frames}/{total_frames_analyzed} frames suspicious"
        }

if __name__ == "__main__":
    # Test with a dummy video if possible, or just print a message
    print("Video detection module ready.")
    # To test, we'd need a video file.
