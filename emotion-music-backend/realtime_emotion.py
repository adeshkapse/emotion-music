import cv2
from deepface import DeepFace

def realtime_emotion():
    cap = cv2.VideoCapture(0)  # 0 = default webcam

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        try:
            # Detect emotions
            result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)

            # Extract emotion
            emotion = result[0]['dominant_emotion']

            # Show emotion on screen
            cv2.putText(frame, f"Emotion: {emotion}", (50, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)

        except Exception as e:
            print("Error:", e)

        # Show video window
        cv2.imshow("Webcam Emotion Detection", frame)

        # Press Q to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    realtime_emotion()
