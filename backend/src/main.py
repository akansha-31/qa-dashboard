from fastapi import FastAPI
from fastapi.websockets import WebSocket
from fastapi.middleware.cors import CORSMiddleware
from .controller.user_controller import router as user_router
from .controller.question_controller import router as question_router
from .controller.comment_controller import router as comment_router
from .system.broadcast import manager

app = FastAPI()

origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
]
# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # frontend URL can be specified
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(user_router)
app.include_router(question_router)
app.include_router(comment_router)


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # If your frontend sends messages, receive here
            data = await websocket.receive_text()
            print("Received from client:", data)
    except Exception:
        pass
    finally:
        manager.disconnect(websocket)