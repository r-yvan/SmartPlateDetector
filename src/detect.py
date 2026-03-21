import cv2
import numpy as np

class Detector:
    def __init__(self, cascade_path=None):
        """
        Initializes the detector. Uses Haar Cascades as a baseline.
        :param cascade_path: Path to the Haar Cascade xml file for number plates.
        """
        if cascade_path is None:
            # We'll use multiple cascades if possible, or just the standard one
            self.plate_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_russian_plate_number.xml')
        else:
            self.plate_cascade = cv2.CascadeClassifier(cascade_path)

    def detect(self, frame):
        """
        Detects plates in the frame using Haar Cascade and a Contour-based fallback.
        :param frame: The input image/frame.
        :return: List of bounding boxes (x, y, w, h).
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # 1. Try Haar Cascade first
        plates = self.plate_cascade.detectMultiScale(gray, 1.1, 4)
        
        if len(plates) > 0:
            return plates
        
        # 2. Fallback: Contour detection (good for hand-drawn rectangles)
        # Apply more aggressive blur and thresholding
        blur = cv2.GaussianBlur(gray, (7, 7), 0)
        edged = cv2.Canny(blur, 30, 200)
        
        # Find contours
        contours, _ = cv2.findContours(edged.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        
        fallback_plates = []
        for c in contours:
            # Approximate the contour
            peri = cv2.arcLength(c, True)
            approx = cv2.approxPolyDP(c, 0.02 * peri, True)
            
            # If our approximated contour has 4 points, we've found a rectangle/plate
            if len(approx) == 4:
                x, y, w, h = cv2.boundingRect(approx)
                
                # Filter by aspect ratio (typically 3:1 to 5:1 for plates)
                # For a hand-drawn sheet, we might be more lenient (2:1 to 6:1)
                aspect_ratio = w / float(h)
                area = w * h
                
                # Area filter: ignore too small or too large
                if 2.0 < aspect_ratio < 6.0 and 2000 < area < 100000:
                    fallback_plates.append([x, y, w, h])
        
        # If we have several contenders, just take the one with the best area or most central
        # For now, return the list (main loop handles all detected boxes)
        return np.array(fallback_plates)

    def crop_plate(self, frame, box):
        """
        Crops the plate from the frame with a bit of padding.
        :param frame: The input frame.
        :param box: The bounding box [x, y, w, h].
        :return: The cropped plate image.
        """
        x, y, w, h = box
        # Add 5px padding if possible
        y1 = max(0, y-5)
        y2 = min(frame.shape[0], y+h+5)
        x1 = max(0, x-5)
        x2 = min(frame.shape[1], x+w+5)
        return frame[y1:y2, x1:x2]

if __name__ == "__main__":
    detector = Detector()
    print("Detector initialized.")

