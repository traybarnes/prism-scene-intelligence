from ultralytics import YOLO


class ObjectTracker:
    def __init__(self, model_name="yolo26n.pt"):
        self.model = YOLO(model_name)

    def track(self, frame):
        results = self.model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml"
        )

        return results[0]

    def get_class_name(self, class_id):
        return self.model.names[int(class_id)]

    def format_track(self, box):
        track_id = int(box.id[0])
        class_id = int(box.cls[0])
        class_name = self.get_class_name(class_id)

        track = {
                "track_id": track_id,
                "class_name": class_name
        }

        return track