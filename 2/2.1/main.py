from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

feedbacks = []

class Feedback(BaseModel):
    name: str
    message: str

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)

    return {"message": f"Feedback received. Thank you, {feedback.name}."}

#curl -X POST http://localhost:8000/feedback -H "Content-Type: application/json" -d "{\"name\": \"Rustam\", \"message\": \"Отличный день! Мне нравится ходить в школу!\"}"