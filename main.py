from fastapi import FastAPI, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from routes.health import router as health_router
from routes.dashboard import router as dashboard_router
from routes.ingestion import router as ingestion_router
from routes.chat import router as chat_router
from security.auth import verify_credentials

app = FastAPI()

app.include_router(health_router)
app.include_router(dashboard_router)

app.include_router(
    ingestion_router,
    dependencies=[Depends(verify_credentials)]
)

app.include_router(
    chat_router,
    dependencies=[Depends(verify_credentials)]
)

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def home():
    return FileResponse("templates/index.html")