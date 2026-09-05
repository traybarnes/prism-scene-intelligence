import cv2

class FrameProcessor:
    def __init__(self):
        pass

    def get_frame_dimensions(self, frame):
        height, width, channel = frame.shape
        return  height, width, channel

    def convert_to_grayscale(self, frame):
        return cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    def resize_frame(self, frame, width, height):
        return cv2.resize(frame, (width, height))

    def blur_frame(self, frame):
        return cv2.GaussianBlur(frame, (5, 5), 0)