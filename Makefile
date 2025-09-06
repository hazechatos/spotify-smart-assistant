# --- Backend ---
dev:
	uvicorn backend.app:app --reload --env-file .env