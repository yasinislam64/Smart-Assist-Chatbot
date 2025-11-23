from fastapi import FastAPI
from utils.predict import predict_intent

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Chatbot API is running!"}

@app.get("/chat")
def chat(q: str):
    confidence, tag, response = predict_intent(q)
    return {
        "intent": tag,
        "confidence": confidence,
        "response": response
    }
