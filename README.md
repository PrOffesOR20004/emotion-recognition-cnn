# 😄 Emotion Recognition Using CNN

A deep learning project that detects human emotions from facial images using a Convolutional Neural Network (CNN) trained on the FER2013 dataset.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.x-orange?style=flat-square)
![Keras](https://img.shields.io/badge/Keras-Deep%20Learning-red?style=flat-square)

---

## 📌 Overview

This project trains a CNN model to classify facial expressions into **7 emotion categories** from grayscale 48x48 face images. The model was trained on the FER2013 dataset and achieves **99.8% confidence** on test predictions.

---

## 🎯 Emotions Detected

| Label | Emotion  |
|-------|----------|
| 0     | Angry    |
| 1     | Disgust  |
| 2     | Fear     |
| 3     | Happy    |
| 4     | Neutral  |
| 5     | Sad      |
| 6     | Surprise |

---

## 🛠️ Technologies Used

| Tool | Purpose |
|------|---------|
| Python 3.12 | Programming language |
| TensorFlow / Keras | Model building and training |
| OpenCV | Image processing |
| NumPy | Numerical operations |
| Matplotlib | Plotting results |
| Scikit-learn | Evaluation metrics |

---

## 📁 Project Structure
emotion-recognition-cnn/
│
├── emotion_recognition_cnn.py
├── test_emotion.py
├── requirements.txt
├── emotion_model.h5
├── dataset/
│   ├── train/
│   └── test/
└── screenshots/
└── training_accuracy.png

---

## 🧠 Model Architecture
Input (48x48x1)
↓
Conv2D(32) → ReLU → MaxPooling
↓
Conv2D(64) → ReLU → MaxPooling
↓
Conv2D(128) → ReLU → MaxPooling
↓
Flatten → Dense(128) → Dropout(0.5)
↓
Dense(7) → Softmax → Emotion Label

---

## 🏋️ Training Details

| Parameter | Value |
|-----------|-------|
| Optimizer | Adam |
| Loss | Categorical Crossentropy |
| Epochs | 20 |
| Batch Size | 32 |
| Train Images | 28,709 |
| Test Images | 7,178 |

---

## 📈 Results

- ✅ Validation Accuracy: **~57%**
- ✅ Test Prediction: **Happy — 99.8% confidence**

![Training Accuracy](screenshots/training_accuracy.png)

---

## 🚀 How to Run

**1. Clone the repository**
```bash
git clone https://github.com/PrOffesOR20004/emotion-recognition-cnn.git
cd emotion-recognition-cnn
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Train the model**
```bash
python3 emotion_recognition_cnn.py
```

**4. Test on your own image**
```bash
python3 test_emotion.py
```

---

## 🔮 Future Improvements

- Real-time webcam emotion detection
- Deploy as web app using Flask or Streamlit
- Improve accuracy using ResNet or VGG
- Mobile deployment using TensorFlow Lite

---

## 👨‍💻 Author

**Rudra Mukherjee**
B.Tech Computer Science Engineering
Amity University

---

## 📄 License

MIT License
