from flask import Flask, render_template, request
import os
import json

import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image


app = Flask(__name__)

MODEL_PATH = "plant_disease_model.h5"
model = load_model(MODEL_PATH)

CLASS_NAMES=['Brinjal Healthy','Brinjal Leaf Spot',
                 'Cauliflower Black Rot','Cauliflower Healthy',
                 'Chili Healthy','Chili Leaf Curl Virus','Coffee Healthy',
                 'Cotton Healthy','Cotton Leaf Curl Virus','Sugarcane Healthy',
                 'Sugarcane Red Rot','Sugarcane Smut','Tea Blister Blight',
                 'Tomato Bacterial Spot','Tomato Early Blight','Tomato Healthy','Tomato Late Blight']

UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load treatments from JSON
with open('knowledge_base/treatments.json', 'r') as f:
    TREATMENTS = json.load(f)

def predict_disease(image_path):
    img = image.load_img(image_path, target_size=(128, 128))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array /= 255.0

    predictions = model.predict(img_array)
    predicted_index = np.argmax(predictions)
    confidence = round(np.max(predictions) * 100, 2)

    disease = CLASS_NAMES[predicted_index]
    return disease, confidence


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    file = request.files['image']
    if file.filename == '':
        return "No selected file", 400

    image_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(image_path)

    # Predict disease
    disease, confidence = predict_disease(image_path)

    # Fetch treatment info
    treatment = TREATMENTS.get(disease, {
        "chemical": "No data available",
        "organic": "No data available",
        "prevention": "No data available"
    })

    return render_template(
        'index.html',
        uploaded_image=image_path,
        disease=disease,
        confidence=confidence,
        treatment=treatment
    )

if __name__ == '__main__':
    app.run(debug=True)
