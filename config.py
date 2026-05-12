from fastapi import HTTPException

CREDS_EXCEPTION = HTTPException(status_code=401, detail="Incorrect login or password")
MISSING_TOKEN_EXCEPTION = HTTPException(status_code=401, detail="Missing refresh or access token")  # мб 403
FORBIDDEN_EXCEPTION = HTTPException(status_code=403, detail="Access denied")
RECORD_NOT_FOUND_EXCEPTION = HTTPException(status_code=404, detail="Record not found")
USERNAME_EXISTS_EXCEPTION = HTTPException(status_code=409, detail="Username is already exists")

ACCESS_TOKEN_LIFESPAN_MINUTES = 15
REFRESH_TOKEN_LIFESPAN_DAYS = 7