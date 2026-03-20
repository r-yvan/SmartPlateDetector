import re

class Validator:
    def __init__(self, pattern=None):
        """
        Initializes the validator with a regex pattern.
        :param pattern: Regex pattern for the national plate format.
        """
        # Default Rwandan format: RAA 000 A
        # The book mentions national emblem might be misread as 'Y'
        if pattern is None:
            self.pattern = r'R[A-Z]{2}\d{3}[A-Z]'
        else:
            self.pattern = pattern

    def validate(self, text):
        """
        Validates the extracted text against the pattern.
        :param text: Extracted string from OCR.
        :return: Boolean indicating validity.
        """
        # Remove whitespace and common noise
        cleaned_text = re.sub(r'[^A-Z\d]', '', text)
        
        # Handle the "emblem misread as Y" case if it's common
        if cleaned_text.startswith('Y'):
            # Replace leading Y with R if the rest matches
            if re.match(r'Y[A-Z]{2}\d{3}[A-Z]', cleaned_text):
                cleaned_text = 'R' + cleaned_text[1:]

        if re.fullmatch(self.pattern, cleaned_text):
            return True, cleaned_text
        return False, cleaned_text

if __name__ == "__main__":
    validator = Validator()
    print(validator.validate("RAA 123 B"))
    print(validator.validate("YAA 123 B"))
