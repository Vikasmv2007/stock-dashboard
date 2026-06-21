from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import models
from database import Base, engine
from routers import auth, prices
from websocket_manager import manager
from scheduler import start_scheduler


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Stock & Crypto Dashboard")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(prices.router)



# Start background scheduler on app startup
@app.on_event("startup")
async def startup_event():
    start_scheduler()


@app.websocket("/ws/prices")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # Keep connection alive, listen for messages (optional)
            data = await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.get("/")

def root():
    return {"message": "Stock & Crypto Dashboard API is running!"}


