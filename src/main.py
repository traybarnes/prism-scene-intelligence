import cv2

from config import APP_NAME, APP_VERSION, WINDOW_TITLE, VIDEO_PATH
from inputs.video_input import VideoInput


def main():
    print(f"Welcome to {APP_NAME}")
    print(f"Version: {APP_VERSION}")
    print(f"Window Title: {WINDOW_TITLE}")
    print(f"Video Path: {VIDEO_PATH}")

    video_source = VideoInput(VIDEO_PATH)

    if video_source.is_opened():
        print("Video opened successfully.")
    else:
        print("Error: Video could not be opened.")
        return

    while True:
        success, frame = video_source.read_frame()

        if not success:
            break

        cv2.imshow("Prism - Video", frame)

        if cv2.waitKey(30) & 0xFF == ord("q"):
            break

    video_source.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()