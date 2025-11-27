import numpy as np
from PIL import Image, ImageChops, ImageEnhance
import os

def convert_to_ela_image(path, quality):
    """
    Generates an ELA (Error Level Analysis) image.
    """
    try:
        original_image = Image.open(path).convert('RGB')
        
        # Save the image at a specific quality to a temporary file
        resaved_path = 'temp_ela.jpg'
        original_image.save(resaved_path, 'JPEG', quality=quality)
        
        # Open the resaved image
        resaved_image = Image.open(resaved_path)
        
        # Calculate the difference between the original and resaved image
        ela_image = ImageChops.difference(original_image, resaved_image)
        
        # Enhance the difference to make it visible
        extrema = ela_image.getextrema()
        max_diff = max([ex[1] for ex in extrema])
        if max_diff == 0:
            max_diff = 1
        scale = 255.0 / max_diff
        
        ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)
        
        # Clean up
        os.remove(resaved_path)
        
        return ela_image
    except Exception as e:
        print(f"Error in ELA: {e}")
        return None

def detect_fake_image(image_path):
    """
    Analyzes an image for potential forgery using ELA.
    Returns a dictionary with result and confidence.
    """
    if not os.path.exists(image_path):
        return {"result": "Error", "confidence": 0.0, "details": "File not found"}

    ela_image = convert_to_ela_image(image_path, 90)
    
    if ela_image is None:
        return {"result": "Error", "confidence": 0.0, "details": "Processing failed"}

    # Simple heuristic: Calculate mean brightness of ELA image
    # Higher mean brightness indicates more compression artifacts/differences, 
    # which MIGHT indicate manipulation if localized, but for a global metric:
    # This is a simplified demo logic.
    
    ela_array = np.array(ela_image)
    mean_diff = np.mean(ela_array)
    
    # Thresholding (Arbitrary for demo purposes)
    # In a real scenario, you'd train a CNN on these ELA images.
    threshold = 20.0 
    
    if mean_diff > threshold:
        result = "FAKE IMAGE (Potential Manipulation)"
        confidence = min((mean_diff / 50.0), 0.99) # Cap at 99%
    else:
        result = "REAL IMAGE"
        confidence = 1.0 - min((mean_diff / 50.0), 0.99)

    return {
        "result": result,
        "confidence": round(confidence * 100, 2),
        "ela_score": round(mean_diff, 2)
    }

if __name__ == "__main__":
    # Test with a dummy file if it exists, or create one
    test_img = "test_image.jpg"
    if not os.path.exists(test_img):
        img = Image.new('RGB', (100, 100), color = 'red')
        img.save(test_img)
    
    print(f"Analyzing {test_img}...")
    print(detect_fake_image(test_img))
    
    # Clean up
    if os.path.exists(test_img):
        os.remove(test_img)
