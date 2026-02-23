from fastapi import FastAPI

app = FastAPI()

@app.post("/calculate")
async def calculate(num1: int, num2: int):
    return  {"result": num1+num2} 

#curl -X POST "http://localhost:8000/calculate?num1=5&num2=10"