from ultralytics import YOLO


class ObjectDetector:
    def __init__(self, model_name="yolo26n.pt"):
        self.model = YOLO(model_name)

    def detect(self,frame):
        results = self.model(frame)

        return results