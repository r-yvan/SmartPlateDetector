import cv2
import numpy as np

class Detector:
    def __init__(self, cascade_path=None):
        """
        Initializes the detector. Uses Haar Cascades as a baseline.
        :param cascade_path: Path to the Haar Cascade xml file for number plates.
        """
        # Defaulting to a standard Haar Cascade for Russian plates (common in OpenCV)
        # In a real scenario, this would be a YOLO model for better accuracy.
        if cascade_path is None:
            self.plate_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_russian_plate_number.xml')
        else:
            self.plate_cascade = cv2.CascadeClassifier(cascade_path)

    def detect(self, frame):
        """
        Detects plates in the frame.
        :param frame: The input image/frame.
        :return: List of bounding boxes (x, y, w, h).
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        plates = self.plate_cascade.detectMultiScale(gray, 1.1, 4)
        return plates

    def crop_plate(self, frame, box):
        """
        Crops the plate from the frame.
        :param frame: The input frame.
        :param box: The bounding box (x, y, w, h).
        :return: The cropped plate image.
        """
        x, y, w, h = box
        return frame[y:y+h, x:x+w]

if __name__ == "__main__":
    # Test detection on a placeholder or dummy image
    detector = Detector()
    print("Detector initialized.")
