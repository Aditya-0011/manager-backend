from functools import lru_cache
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from configs.config import Settings
from routes.portfolio import router as portfolio_router
from routes.auth import router as auth_router

@lru_cache
def get_settings():
    return Settings()

if get_settings().environment != "dev":
    app = FastAPI(
        openapi_url=None,
        docs_url=None,
        redoc_url=None,
        )
else:
    app = FastAPI(title=get_settings().app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["Content-Type", "Authorization"],
)


@app.get("/")
async def root():
    return {"message": "Hello World"}


app.include_router(portfolio_router, prefix="/portfolio", tags=["portfolio"])
app.include_router(auth_router, prefix="/auth", tags=["auth"])