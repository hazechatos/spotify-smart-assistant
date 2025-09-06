from fastapi import APIRouter, Request
from fastapi.responses import RedirectResponse
import os, requests

router = APIRouter()

# Spotify OAuth settings (from .env)
CLIENT_ID = os.getenv("SPOTIFY_CLIENT_ID")
print(CLIENT_ID)
CLIENT_SECRET = os.getenv("SPOTIFY_CLIENT_SECRET")
REDIRECT_URI = os.getenv("SPOTIFY_REDIRECT_URI")
SCOPES = "playlist-modify-public playlist-modify-private user-read-email"

@router.get("/login")
def login():
    """Step 1: Redirect user to Spotify for authorization."""
    url = (
        "https://accounts.spotify.com/authorize"
        f"?client_id={CLIENT_ID}"
        f"&response_type=code"
        f"&redirect_uri={REDIRECT_URI}"
        f"&scope={SCOPES}"
    )
    return RedirectResponse(url)

@router.get("/callback")
def callback(request: Request, code: str):
    """Step 2: Spotify redirects back with a code → exchange for tokens."""
    token_url = "https://accounts.spotify.com/api/token"
    payload = {
        "grant_type": "authorization_code",
        "code": code,
        "redirect_uri": REDIRECT_URI,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
    }
    response = requests.post(token_url, data=payload)
    tokens = response.json()
    # Here you’d typically store tokens in session/db
    return tokens

@router.get("/refresh")
def refresh(refresh_token: str):
    """Step 3: Refresh access token when expired."""
    token_url = "https://accounts.spotify.com/api/token"
    payload = {
        "grant_type": "refresh_token",
        "refresh_token": refresh_token,
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
    }
    response = requests.post(token_url, data=payload)
    return response.json()
