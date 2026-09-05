from ultralytics import YOLO

import detection


class ObjectDetector:
    def __init__(self, model_name="yolo26n.pt"):
        self.model = YOLO(model_name)

    def detect(self, frame):
        results = self.model(frame)
        boxes = results[0].boxes
        detections = self.format_detections(boxes)
        annotated_frame = results[0].plot()

        return detections, annotated_frame

    def get_class_name(self, class_id):
        return self.model.names[int(class_id)]

    def format_detection(self, box):
        class_id = box.cls[0]
        class_name = self.get_class_name(class_id)
        confidence = float(box.conf[0])
        bounding_box = box.xyxy[0].tolist()

        detection = {
            "class_name": class_name,
            "confidence": confidence,
            "bounding_box": bounding_box
    }

    def format_detections(self, boxes):
        detections = []

        for box in boxes:
            detection = self.format_detection(box)
            detections.append(detection)

        return detections
