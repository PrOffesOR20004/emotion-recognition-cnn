import tensorflow as tf
import numpy as np
import cv2
import matplotlib.pyplot as plt

emotion_labels = ['Angry', 'Disgust', 'Fear', 'Happy', 'Neutral', 'Sad', 'Surprise']

model = tf.keras.models.load_model('emotion_model.h5')

img_path = 'test_image.jpg'

img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
img_resized = cv2.resize(img, (48, 48))
img_normalized = img_resized / 255.0
img_input = img_normalized.reshape(1, 48, 48, 1)

prediction = model.predict(img_input)
predicted_emotion = emotion_labels[np.argmax(prediction)]
confidence = np.max(prediction) * 100

plt.imshow(img_resized, cmap='gray')
plt.title(f'Predicted: {predicted_emotion} ({confidence:.1f}%)')
plt.axis('off')
plt.show()

print(f'Emotion: {predicted_emotion}')
print(f'Confidence: {confidence:.1f}%')
