from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import numpy as np
import tensorflow as tf
import pickle
import json

# Hard-coded patterns for greetings and reviews
GREETINGS = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening", "yo", "howdy"]
REVIEW_PATTERNS = ["review", "leave a review", "rate", "feedback", "submit review", "write review", "post review", "add my review"]

# Load resources
model = tf.keras.models.load_model("model/intent_model.h5")
tokenizer = pickle.load(open("model/tokenizer.pkl", "rb"))
labels = pickle.load(open("model/labels.pkl", "rb"))
intents = json.load(open("data/intents.json"))

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For local testing
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

def predict_intent(text):
    text_lower = text.lower()
    
    # Check greetings first
    for greet in GREETINGS:
        if greet in text_lower:
            return "greeting"
    
    # Check review patterns
    for review in REVIEW_PATTERNS:
        if review in text_lower:
            return "leave_review"

    # Otherwise, use the model
    seq = tokenizer.texts_to_sequences([text])
    padded = tf.keras.preprocessing.sequence.pad_sequences(seq, maxlen=7, truncating='post')
    prediction = model.predict(padded)
    confidence = np.max(prediction)

    if confidence < 0.5:
        return "fallback"

    label = labels[np.argmax(prediction)]
    return label

@app.post("/chat")
def chat(req: ChatRequest):
    tag = predict_intent(req.message)

    for intent in intents["intents"]:
        if intent["tag"] == tag:
            return {"reply": np.random.choice(intent["responses"])}

    return {"reply": "Sorry, I didn't understand that."}

@app.get("/")
def home():
    return {"message": "Chatbot API is running!"}
