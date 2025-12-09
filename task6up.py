from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
import uvicorn

app = FastAPI()

connections = []

@app.get("/")
async def home():
    return FileResponse("templates/chat.html")

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    connections.append(websocket)

    await broadcast_message("Система", "Новый пользователь подключился", "system")

    try:
        while True:
            message = await websocket.receive_text()

            await broadcast_message("Пользователь", message, "user")

    except WebSocketDisconnect:
        connections.remove(websocket)
        await broadcast_message("Система", "Пользователь отключился", "system")


async def broadcast_message(user: str, message: str, msg_type: str):
    data = {
        "user": user,
        "message": message,
        "type": msg_type
    }

    for connection in connections:
        try:
            await connection.send_json(data)
        except:
            if connection in connections:
                connections.remove(connection)
uvicorn.run(app)