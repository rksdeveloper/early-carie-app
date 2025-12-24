# Early Caries Detection on Intraoral Photographs using CNNs

This project is an end-to-end AI-based system for detecting early dental caries from intraoral photographs using deep learning. A CNN model (MobileNet) is trained and integrated with a web application to provide real-time predictions.

---

## 📌 Problem Statement
Dental caries is a common oral disease, and early-stage caries are often difficult to detect through visual inspection. Delayed detection can lead to serious dental complications. This project aims to assist early detection using artificial intelligence and image analysis.

---

## 🎯 Objectives
- Detect early dental caries from intraoral images
- Build a CNN-based deep learning model
- Integrate the trained model with a web application
- Provide real-time prediction with confidence score

---

## 🧠 Methodology
- A CNN model based on MobileNet architecture was trained using transfer learning
- The dataset was split into training, validation, and testing sets
- Class imbalance was handled during training
- The trained model was deployed using a Flask backend
- A React-based frontend was developed for user interaction

---

## 🏗️ System Architecture
User
↓
React Frontend (Image Upload)
↓
Flask Backend (API)
↓
Image Preprocessing
↓
CNN Model (MobileNet)
↓
Prediction + Confidence
↓
Result shown on Frontend


---

## 📁 Project Structure

Early-Caries-APP/
│
├── frontend/ # React frontend
│ ├── public/
│ └── src/
│ ├── components/
│ ├── App.js
│ └── index.js
│
├── backend/ # Flask backend
│ ├── model/
│ │ └── early_caries_mobilenet.h5
│ ├── utils/
│ │ └── preprocess.py
│ ├── app.py
│ └── requirements.txt
│
└── README.md


---

## ⚙️ Technologies Used
- Frontend: React.js, HTML, CSS, JavaScript
- Backend: Flask (Python)
- Deep Learning: TensorFlow / Keras
- Model: CNN (MobileNet)

---

## ▶️ How to Run the Project

### Backend
```bash
cd backend
pip install -r requirements.txt
python app.py

Backend runs on: 

http://localhost:5000

Frontend
cd frontend
npm install
npm start

Frontend runs on:
http://localhost:3000


📊 Output

Prediction:

    Caries Detected

    No Caries Detected

Confidence score displayed with prediction


⚠️ Disclaimer

This project is developed for educational and research purposes only and is not intended to replace professional dental diagnosis.


🚀 Future Scope

Multi-class dental disease classification

Explainable AI using Grad-CAM

Cloud deployment

Integration with clinical systems
