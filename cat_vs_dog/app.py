import os
import numpy as np
from flask import Flask, request, render_template, redirect, url_for
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Configuration
MODEL_PATH = 'cats_vs_dogs_model.h5'
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}

# Create upload folder if it does not exist
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load the trained model
model = load_model(MODEL_PATH)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def predict_image(img_path):
    """
    Loads an image, preprocesses it to match the training format (128x128, normalized),
    and returns the prediction label and confidence score.
    """
    # Load and resize image
    img = image.load_img(img_path, target_size=(128, 128))
    
    # Convert to numpy array
    img_array = image.img_to_array(img)
    
    # Normalize pixel values (same as training)
    img_array = img_array / 255.0
    
    # Add batch dimension (1, 128, 128, 3)
    img_array = np.expand_dims(img_array, axis=0)
    
    # Predict
    prediction = model.predict(img_array)
    probability = float(prediction[0][0])
    
    # Thresholding
    if probability > 0.5:
        return "Dog", probability
    else:
        return "Cat", 1 - probability

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' not in request.files:
            return redirect(request.url)
        
        file = request.files['file']
        
        if file.filename == '':
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            
            # Get prediction
            label, confidence = predict_image(filepath)
            
            return render_template('index.html', 
                                   prediction=label, 
                                   confidence=round(confidence * 100, 2), 
                                   image_path=filepath)
    
    return render_template('index.html', prediction=None)

if __name__ == '__main__':
    app.run(debug=True)