import numpy as np
import tensorflow as tf
from PIL import Image

# Load the saved model
model = tf.keras.models.load_model(r"H:\aiml_pro\trained_model.keras")
print("Model loaded successfully!")

# Load a sample image (replace with your image path)
image_path = r"H:\aiml_pro\datasets\id\augmented_0_8490012.jpeg"
img = Image.open(image_path).convert('L')  # convert to grayscale
img = img.resize((256, 256))               # resize to model input
img_array = np.array(img)[..., np.newaxis] # add channel dimension
img_array = np.expand_dims(img_array, axis=0)  # add batch dimension

# Normalize if needed
img_array = img_array / 255.0

# Predict
prediction = model.predict(img_array)
class_index = np.argmax(prediction)
class_names = ["RVP", "ID", "HAND4"]
print(f"Predicted class: {class_names[class_index]}")
