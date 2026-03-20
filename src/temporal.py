from collections import Counter

class TemporalFilter:
    def __init__(self, buffer_size=5):
        """
        Initializes the temporal filter.
        :param buffer_size: Number of frames to confirm a plate.
        """
        self.buffer_size = buffer_size
        self.plate_buffer = []

    def add_candidate(self, plate_text):
        """
        Adds a plate candidate to the buffer.
        :param plate_text: Extracted and validated plate text.
        """
        if plate_text:
            self.plate_buffer.append(plate_text)
            if len(self.plate_buffer) > self.buffer_size:
                self.plate_buffer.pop(0)

    def get_confirmed_plate(self):
        """
        Returns the most frequent plate in the buffer if it meets the threshold.
        :return: Confirmed plate string or None.
        """
        if not self.plate_buffer:
            return None
        
        counts = Counter(self.plate_buffer)
        most_common, count = counts.most_common(1)[0]
        
        # If at least 60% of the buffer agrees
        if count >= (self.buffer_size // 2 + 1):
            return most_common
        return None

if __name__ == "__main__":
    tf = TemporalFilter()
    tf.add_candidate("RAA123B")
    tf.add_candidate("RAA123B")
    tf.add_candidate("RAA123B")
    print(tf.get_confirmed_plate())
