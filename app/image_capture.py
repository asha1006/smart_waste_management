import cv2
import os
from datetime import datetime

def capture_image():
    # Initialize camera
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        raise IOError("Cannot access camera")

    ret, frame = cap.read()
    cap.release()

    if not ret:
        raise IOError("Failed to capture image")

    # Create folder if it doesn't exist
    os.makedirs("static/images", exist_ok=True)

    # Save image
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"waste_{timestamp}.jpg"
    save_path = os.path.join("static", "images", filename)
    cv2.imwrite(save_path, frame)

    return save_path
