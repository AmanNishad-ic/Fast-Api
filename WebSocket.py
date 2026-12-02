
from fastapi import FastAPI, WebSocket, WebSocketDisconnect

app = FastAPI(
    title="WebSocket Learning API",
    description="Learn and test WebSocket with FastAPI",
    version="1.0.0"
)


@app.get("/")
async def home():
    return {"message": "WebSocket Server is Running"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()

    print("Client Connected!")

    try:
        while True:

            message = await websocket.receive_text()

            print(f"Client: {message}")

            response = {
                "message": f"Server received: {message}",
                "status": "success"
            }

            await websocket.send_json(response)

    except WebSocketDisconnect:
        print("Client Disconnected!")


