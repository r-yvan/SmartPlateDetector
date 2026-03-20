import pytesseract
import re

class OCR:
    def __init__(self):
        """
        Initializes the OCR engine.
        Make sure tesseract is installed on the system.
        """
        # Tesseract configuration for alphanumeric characters
        self.config = "-c tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 --psm 7"

    def extract_text(self, processed_img):
        """
        Extracts text from the preprocessed image.
        :param processed_img: The aligned and preprocessed plate image.
        :return: Extracted string.
        """
        text = pytesseract.image_to_string(processed_img, config=self.config)
        return text.strip()

    def refine_text(self, text):
        """
        Handles common character confusions like O/0, B/8, S/5.
        :param text: Raw OCR text.
        :return: Refined text.
        """
        # Logic described in the book (OCR imperfection handling)
        # This is often context-dependent based on the plate format.
        # For Rwanda (common in these docs), it might be ABC 123 D
        
        # Example refinement: if a character is expected to be a number but is 'O', make it '0'
        # For simplicity, we'll return the text and let the validator handle specific patterns
        return text.replace('O', '0').replace('I', '1').replace('B', '8').replace('S', '5')

if __name__ == "__main__":
    ocr = OCR()
    print("OCR initialized.")
