from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

app = FastAPI()

feedbacks = []

class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)
    
    @field_validator('message')
    @classmethod
    def validate_bad_words(cls, m):
        bad_words = ['крингк', 'рофл', 'вайб']
        m_lower = m.lower()
        
        for word in bad_words:
            if word in m_lower:
                raise ValueError('Использование недопустимых слов')
        return m

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}

'''
@app.get("/feedbacks")
async def get_feedbacks():
    return {"feedbacks": feedbacks, "total": len(feedbacks)}
'''

#curl -X POST http://localhost:8000/feedback -H "Content-Type: application/json" -d "{\"name\": \"Артур\", \"message\": \"Это тяжело, но я справлюсь!\"}"

#curl -X POST http://localhost:8000/feedback -H "Content-Type: application/json" -d "{\"name\": \"A\", \"message\": \"Какой-то кринг у вас тут происходит...\"}"