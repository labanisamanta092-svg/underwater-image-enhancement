
import cv2
import numpy as np

def enhance_underwater_image(image):
    """
    Enhance an underwater image using CLAHE and saturation adjustment.
    Input and output image format: BGR.
    """

    if image is None:
        raise ValueError("Input image is empty or could not be loaded.")

    # Step 1: Convert BGR to LAB
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)
    l, a, b = cv2.split(lab)

    # Step 2: Apply CLAHE to the L channel
    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )
    enhanced_l = clahe.apply(l)

    # Step 3: Merge LAB channels and convert back to BGR
    enhanced_lab = cv2.merge((enhanced_l, a, b))
    enhanced = cv2.cvtColor(enhanced_lab, cv2.COLOR_LAB2BGR)

    # Step 4: Adjust colour saturation in HSV
    hsv = cv2.cvtColor(enhanced, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)

    s = cv2.convertScaleAbs(s, alpha=1.25, beta=5)

    # Step 5: Convert back to BGR
    result = cv2.merge((h, s, v))
    result = cv2.cvtColor(result, cv2.COLOR_HSV2BGR)

    return result
