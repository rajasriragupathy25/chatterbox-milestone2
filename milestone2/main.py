from fastapi import FastAPI, WebSocket, WebSocketDisconnect
import uvicorn

app = FastAPI()

# storing connected users
connected_users = []


@app.get("/")
async def check_server():
    return {"msg": "Chatterbox WebSocket server is running successfully"}


@app.websocket("/ws/{name}")
async def websocket_chat(websocket: WebSocket, name: str):

    await websocket.accept()
    connected_users.append(websocket)

    print(f"{name} connected")

    # sending welcome message only to that user
    await websocket.send_text(f"Welcome {name}! You are now connected.")

    try:
        while True:
            text = await websocket.receive_text()
            print(f"{name}: {text}")

            # sending message to all users
            for user in connected_users:
                await user.send_text(f"{name} says: {text}")

    except WebSocketDisconnect:
        connected_users.remove(websocket)
        print(f"{name} disconnected")

        # informing others
        for user in connected_users:
            await user.send_text(f"{name} left the chat")
            

if __name__ == "_main_":
