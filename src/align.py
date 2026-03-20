import cv2
import numpy as np

class Aligner:
    def preprocess(self, plate_img):
        """
        Applies grayscale, blur, and thresholding to the plate image.
        :param plate_img: Cropped plate image.
        :return: Preprocessed image.
        """
        gray = cv2.cvtColor(plate_img, cv2.COLOR_BGR2GRAY)
        # Apply bilateral filter to remove noise while keeping edges sharp
        blur = cv2.bilateralFilter(gray, 11, 17, 17)
        # Thresholding
        _, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        return thresh

    def align(self, plate_img):
        """
        Performs alignment/perspective correction if needed.
        For now, returns the preprocessed image.
        :param plate_img: Cropped plate image.
        :return: Aligned and preprocessed image.
        """
        # In a more advanced implementation, 
        # we would find the 4 corners of the plate and use warpPerspective.
        processed = self.preprocess(plate_img)
        return processed

if __name__ == "__main__":
    aligner = Aligner()
    print("Aligner initialized.")
