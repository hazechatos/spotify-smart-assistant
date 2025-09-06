from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_recommendations(prompt: str):
    # (In MVP: parse prompt, call Spotify API, return tracks)
    return {"tracks": ["track1", "track2"]}