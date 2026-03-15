# Emotion Recognition Using CNN

A deep learning project that detects human emotions from facial images using a CNN trained on the FER2013 dataset.

## Emotions Detected

| Label | Emotion  |
|-------|----------|
| 0     | Angry    |
| 1     | Disgust  |
| 2     | Fear     |
| 3     | Happy    |
| 4     | Neutral  |
| 5     | Sad      |
| 6     | Surprise |

## Technologies Used
- Python 3.12, TensorFlow, Keras, OpenCV, NumPy, Matplotlib, Scikit-learn

## Model Architecture
- Conv2D(32) → MaxPooling → Conv2D(64) → MaxPooling → Conv2D(128) → MaxPooling → Flatten → Dense(128) → Dropout(0.5) → Dense(7, softmax)

## Results
- Validation Accuracy: ~57%
- Test Prediction: Happy with 99.8% confidence

## How to Run
pip install -r requirements.txt
python3 emotion_recognition_cnn.py
python3 test_emotion.py

## Author
Rudra Mukherjee — B.Tech CSE, Amity University
```

Click **Commit changes**.

---

**2 — Also delete `.DS_Store`** — it's a useless Mac system file. Run in terminal:
```
echo ".DS_Store" >> .gitignore
git rm --cached .DS_Store
git add .
git commit -m "Remove DS_Store"
git push
