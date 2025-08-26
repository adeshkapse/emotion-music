import cv2
from deepface import DeepFace

def analyze_emotion(video_path):
    cap = cv2.VideoCapture(video_path)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        try:
            # Analyze emotion on the current frame
            analysis = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
            print("Detected emotion:", analysis[0]['dominant_emotion'])
        except Exception as e:
            print("Error:", e)
            continue

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    analyze_emotion("test.mp4")  # Replace with your video path
