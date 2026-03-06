from flask import Flask, request, jsonify
from flask_cors import CORS
from transformers import XLMRobertaTokenizer, XLMRobertaForSequenceClassification
import torch

app = Flask(__name__)
CORS(app)

# Load pre-trained model and tokenizer
model = XLMRobertaForSequenceClassification.from_pretrained("models")
tokenizer = XLMRobertaTokenizer.from_pretrained("models")

# Prediction route
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()  # Get input data as JSON
        text = data['text']  # Extract text from the JSON payload
        
        # Preprocess the text (tokenization and padding)
        inputs = tokenizer(text, return_tensors='pt', truncation=True, padding=True, max_length=512)

        # Get model prediction
        with torch.no_grad():
            outputs = model(**inputs)
            logits = outputs.logits

        # Apply softmax to get probabilities and find the predicted label
        predictions = torch.nn.functional.softmax(logits, dim=-1)
        predicted_class = torch.argmax(predictions, dim=-1).item()

        # Return the result as a JSON response
        if predicted_class == 1:
            prediction = "spam"
        else:
            prediction = "ham"

        return jsonify({"prediction": prediction})

    except Exception as e:
        return jsonify({"error": str(e)}), 400


# Test route to check if Flask is running
@app.route('/')
def home():
    return "Flask is running!"

if __name__ == '__main__':
    app.run(debug=True)
