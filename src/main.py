import cv2

from config import APP_NAME, APP_VERSION, WINDOW_TITLE, VIDEO_PATH
from inputs.video_input import VideoInput
from processing.frame_processor import FrameProcessor
from detection.object_detector import ObjectDetector
from tracking.object_tracker import ObjectTracker

def main():
    print(f"Welcome to {APP_NAME}")
    print(f"Version: {APP_VERSION}")
    print(f"Window Title: {WINDOW_TITLE}")
    print(f"Video Path: {VIDEO_PATH}")

    video_source = VideoInput(VIDEO_PATH)
    frame_processor = FrameProcessor()
    object_detector = ObjectDetector()
    object_tracker = ObjectTracker()

    if video_source.is_opened():
        print("Video opened successfully.")
    else:
        print("Error: Video could not be opened.")
        return

    dimensions_printed = False

    while True:
        success, frame = video_source.read_frame()

        if not success:
            break

        if not dimensions_printed:
            height, width, channel = frame_processor.get_frame_dimensions(frame)

            print(f"Frame Height: {height}")
            print(f"Frame Width: {width}")
            print(f"Frame Channels: {channel}")

            dimensions_printed = True

        resized_frame = frame_processor.resize_frame(frame, 960, 540)
        grayscale_frame = frame_processor.convert_to_grayscale(resized_frame)
        blurred_frame = frame_processor.blur_frame(grayscale_frame)

        detections, annotated_frame = object_detector.detect(resized_frame)

        tracking_result = object_tracker.track(resized_frame)

        for box in tracking_result.boxes:
            if box.id is not None:

                track = object_tracker.format_track(box)

                print(track)

        print(f"Prism detected {len(detections)} objects.")

        cv2.imshow("Prism - Video", annotated_frame)

        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

    video_source.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()