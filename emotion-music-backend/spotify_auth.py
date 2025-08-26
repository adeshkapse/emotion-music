import requests
import base64
import os
from fastapi import APIRouter

router = APIRouter()

# Load credentials (replace with yours OR set as env vars)
CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID", "284c89e35d8a416dab30f740415199e9")
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET", "75ec9b86b7c543179ccd6bf8015e3e0b")

@router.get("/spotify/token")
def get_spotify_token():
    """
    Get access token using Client Credentials flow.
    (No user login needed, only works for public playlists/tracks)
    """
    auth_str = f"{CLIENT_ID}:{CLIENT_SECRET}"
    b64_auth = base64.b64encode(auth_str.encode()).decode()

    url = "https://accounts.spotify.com/api/token"
    headers = {"Authorization": f"Basic {b64_auth}"}
    data = {"grant_type": "client_credentials"}

    response = requests.post(url, headers=headers, data=data)
    return response.json()
