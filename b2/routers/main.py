from fastapi import FastAPI

from routers.profile import router

app = FastAPI(
    title="User Profile API"
)

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "User Profile API"
    }