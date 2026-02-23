from fastapi import FastAPI
from models import User

app = FastAPI()

user = User(name="Иван Егоров", id=1)

@app.get("/users")
async def get_user():
    return user
