import cv2


class VideoInput:
    def __init__(self, video_path):
        self.video_path = video_path
        self.video = cv2.VideoCapture(video_path)

    def is_opened(self):
        return self.video.isOpened()

    def read_frame(self):
        return self.video.read()

    def release(self):
        self.video.release()