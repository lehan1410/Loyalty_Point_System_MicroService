
import os

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "E4N7uVrdHtXKT6kBVVqNAcesrmJPe6SwQU5WCb1Y")
    CORS_ALLOWED_ORIGINS = os.getenv("CORS_ALLOWED_ORIGINS", "*")
    GATEWAY_DOMAIN = os.getenv("GATEWAY_DOMAIN", "https://loyalty-point-system.onrender.com")
