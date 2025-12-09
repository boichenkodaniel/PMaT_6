from fastapi import FastAPI
from datetime import datetime
import uvicorn
app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Привет от FastAPI!", "time": datetime.now().isoformat()}

@app.get("/user/{user_id}")
def get_user(user_id: int):
    return {
        "user_id": user_id,
        "name": f"Пользователь {user_id}",
        "active": True
    }

uvicorn.run(app)