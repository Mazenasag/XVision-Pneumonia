from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

# Load the trained model
model = load_model('model/vgg16_chest_xray.h5')

# Class labels
classes = ['NORMAL', 'PNEUMONIA']

def predict_image(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    prediction = model.predict(img_array)[0][0]
    predicted_class = classes[1] if prediction > 0.5 else classes[0]
    confidence = prediction if prediction > 0.5 else 1 - prediction
    return predicted_class, confidence

# 📄 Landing page with intro
@app.route('/')
def home():
    return render_template('index.html')

# 🔍 Diagnosis page for prediction
@app.route('/diagnose')
def diagnose():
    return render_template('diagnose.html')

# 🧠 Prediction logic
@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files or request.files['file'].filename == '':
        return redirect(url_for('diagnose'))

    file = request.files['file']
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    prediction, confidence = predict_image(filepath)
    return render_template('diagnose.html', prediction=prediction, confidence=confidence, image=file.filename)

# 🖼️ Serve uploaded images
@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(debug=True)
