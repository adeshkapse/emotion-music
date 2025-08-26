from fastapi import FastAPI
from fastapi.responses import JSONResponse
import cv2
import threading
from deepface import DeepFace
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from spotify_auth import router as spotify_router


app = FastAPI()

# Allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Spotify routes
app.include_router(spotify_router, prefix="/api")


# Shared variable for detected emotion
current_emotion = {"emotion": "neutral"}

def emotion_detection_loop():
    global current_emotion
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            continue

        try:
            result = DeepFace.analyze(frame, actions=["emotion"], enforce_detection=False)
            emotion = result[0]["dominant_emotion"]
            current_emotion["emotion"] = emotion
        except Exception as e:
            current_emotion["emotion"] = "unknown"

        # Show live preview (optional)
        cv2.putText(frame, f"Emotion: {current_emotion['emotion']}", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        cv2.imshow("Webcam - Emotion Detection", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

# Start emotion detection in background thread
threading.Thread(target=emotion_detection_loop, daemon=True).start()

@app.get("/emotion")
async def get_emotion():
    return JSONResponse(content=current_emotion)
