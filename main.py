import numpy as np
import tensorflow as tf
import tensorflow_hub as hub
from PIL import Image
import matplotlib.pyplot as plt

# Load the style transfer model from TensorFlow Hub
hub_module = hub.load('https://tfhub.dev/google/magenta/arbitrary-image-stylization-v1-256/2')

# Define functions to load and preprocess images
def load_image(image_path, max_dim=512):
    img = Image.open(image_path)
    long = max(img.size)
    scale = max_dim / long
    img = img.resize((round(img.size[0] * scale), round(img.size[1] * scale)), Image.ANTIALIAS)
    img = np.asarray(img)
    img = tf.image.convert_image_dtype(img, tf.float32)
    img = img[tf.newaxis, :]
    return img

def imshow(image, title=None):
    if len(image.shape) > 3:
        image = tf.squeeze(image, axis=0)
    plt.imshow(image)
    if title:
        plt.title(title)
    plt.axis("off")

# Synthetic data: Create dummy images using numpy
content_image_np = np.random.rand(256, 256, 3)
style_image_np = np.random.rand(256, 256, 3)

# Convert numpy arrays to TensorFlow tensors
content_image = tf.convert_to_tensor(content_image_np, dtype=tf.float32)[tf.newaxis, ...]
style_image = tf.convert_to_tensor(style_image_np, dtype=tf.float32)[tf.newaxis, ...]

# Perform style transfer
try:
    stylized_image = hub_module(tf.constant(content_image), tf.constant(style_image))[0]

    # Display the images
    plt.figure(figsize=(10, 5))
    plt.subplot(1, 3, 1)
    imshow(content_image, 'Content Image')

    plt.subplot(1, 3, 2)
    imshow(style_image, 'Style Image')

    plt.subplot(1, 3, 3)
    imshow(stylized_image, 'Stylized Image')

    plt.tight_layout()
    plt.show()

except Exception as e:
    print(f"An error occurred during style transfer: {e}")
    print("Check TensorFlow and TensorFlow Hub installation and versions.")
    print("Also, ensure internet connectivity to download the model.")