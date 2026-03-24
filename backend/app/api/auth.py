from fastapi import APIRouter,Request, HTTPException
from fastapi.responses import RedirectResponse
from jose import jwt
from fastapi.responses import JSONResponse
import httpx

from app.core.config import settings
from app.core.security import create_access_token, get_current_user
from app.services.user_service import get_or_create_user

router = APIRouter()

@router.get("/auth/google")
def google_login():
    # Redirect the user to Google's OAuth 2.0 server
    google_auth_url = (
        "https://accounts.google.com/o/oauth2/v2/auth"
        "?response_type=code"
        f"&client_id={settings.GOOGLE_CLIENT_ID}"
        f"&redirect_uri={settings.GOOGLE_REDIRECT_URI}"
        "&scope=openid%20email%20profile"
    )
    return RedirectResponse(google_auth_url)

@router.get("/auth/google/callback")
def google_callback(request: Request):
    code = request.query_params.get("code")

    if not code:
        raise HTTPException(status_code=400, detail="Authorization code not provided")
    
    with httpx.Client() as client:
        token_res = client.post(
            "https://oauth2.googleapis.com/token",
            data={
                "code": code,
                "client_id": settings.GOOGLE_CLIENT_ID,
                "client_secret": settings.GOOGLE_CLIENT_SECRET,
                "redirect_uri": settings.GOOGLE_REDIRECT_URI,
                "grant_type": "authorization_code",
            },
        )
    
    token_json = token_res.json()
    id_token = token_json["id_token"]


    payload = jwt.get_unverified_claims(id_token)

    email = payload["email"]
    name = payload.get("name")
    avatar = payload.get("picture")
    provider_id = payload["sub"]

    user_id = get_or_create_user(email, name, avatar, provider_id)

    token = create_access_token({
        "user_id": str(user_id),
        "email": email
    })

    return RedirectResponse(
    url=f"{settings.FRONTEND_URL}/auth/success?token={token}"
)