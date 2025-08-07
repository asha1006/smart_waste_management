from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
import numpy as np

model = load_model('models/trained_model.h5')
classes = ['cardboard', 'glass', 'metal', 'paper', 'plastic', 'trash']

def predict_waste(img_path):
    img = load_img(img_path, target_size=(64,64))
    img_array = img_to_array(img) / 255.0
    img_array = np.expand_dims(img_array, axis=0)
    predictions = model.predict(img_array)
    return classes[np.argmax(predictions)]
