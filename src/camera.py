import cv2

class Camera:
    def __init__(self, source=0):
        """
        Initializes the camera or video source.
        :param source: 0 for webcam, or path to video file.
        """
        self.cap = cv2.VideoCapture(source)
        if not self.cap.isOpened():
            raise ValueError(f"Could not open video source: {source}")

    def get_frame(self):
        """
        Reads a frame from the source.
        :return: (ret, frame)
        """
        return self.cap.read()

    def release(self):
        """
        Releases the video capture.
        """
        self.cap.release()

if __name__ == "__main__":
    cam = Camera()
    ret, frame = cam.get_frame()
    if ret:
        cv2.imshow("Test Frame", frame)
        cv2.waitKey(0)
    cam.release()
    cv2.destroyAllWindows()
