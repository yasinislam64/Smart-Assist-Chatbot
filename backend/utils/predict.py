import json
import numpy as np
import tensorflow as tf
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle

# Load model + tokenizer + labels
model = tf.keras.models.load_model("model/intent_model.h5")

with open("model/tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

with open("model/labels.pkl", "rb") as f:
    labels = pickle.load(f)

with open("data/intents.json") as f:
    data = json.load(f)

def predict_intent(text):
    seq = tokenizer.texts_to_sequences([text])
    padded = pad_sequences(seq, maxlen=10, padding='post')
    pred = model.predict(padded)[0]
    
    tag = labels[np.argmax(pred)]
    confidence = float(np.max(pred))

    # Get a random response
    for intent in data["intents"]:
        if intent["tag"] == tag:
            response = np.random.choice(intent["responses"])
            return confidence, tag, response

    return confidence, tag, "I'm not sure how to respond to that."
