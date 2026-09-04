from config import APP_NAME, APP_VERSION, WINDOW_TITLE, VIDEO_PATH
import cv2

def main():
   print(f"Welcome to {APP_NAME}")
   print(f"Version: {APP_VERSION}")
   print(f"Window Title: {WINDOW_TITLE}")
   print(f"VideoPath: {VIDEO_PATH}")

   video =cv2.VideoCapture(VIDEO_PATH)

   if video.isOpened():
       print("Video opened successfully.")
   else:
       print("Error: Video could not be opened.")

   success, frame = video.read()

   while True:

       success, frame = video.read()

       if not success:
           break
       cv2.imshow("Prism -Video", frame) 

       if cv2.waitKey(30) & 0xFF == ord('q'):
           break

   video.release()
   cv2.destroyAllWindows()



if __name__ == "__main__":
    main()