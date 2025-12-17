# 🎨 Air Canvas using Hand Gesture Recognition

A real-time virtual drawing application that allows users to draw in the air using hand gestures, built with OpenCV and MediaPipe. The system tracks the user’s index finger through a webcam feed and converts hand movements into digital drawings with on-screen color selection.

## 📌 Overview
This project demonstrates the use of computer vision and human–computer interaction (HCI) techniques to create a gesture-controlled drawing interface. It enables intuitive, contactless interaction without the need for physical input devices.

## ✨ Key Features
- Real-time hand landmark detection using MediaPipe
- Draw using index finger movement
- On-screen color selection tabs
- Clear canvas option
- Save drawings as image files
- Smooth and responsive drawing experience

## 🛠️ Technologies Used
Python 3.10, OpenCV, MediaPipe, NumPy

## 📂 Project Structure
air-canvas-hand-gesture/
├── air_canvas_mediapipe.py
├── README.md
├── LICENSE
└── requirements.txt

## ⚙️ Setup & Installation
1. Clone the repository  
git clone https://github.com/your-username/air-canvas-hand-gesture.git  
cd air-canvas-hand-gesture  

2. Create and activate virtual environment  
py -3.10 -m venv venv  
venv\Scripts\activate  

3. Install dependencies  
pip install mediapipe opencv-python numpy  

4. Run the application  
python air_canvas_mediapipe.py  

## 🖐️ How to Use
Show one hand to the webcam. Use your index finger to draw. Touch the color tabs at the top to change drawing color. Touch CLEAR to erase the canvas. Press `s` to save the drawing. Press `q` to exit.

## 🧠 Working Principle
MediaPipe detects 21 hand landmarks in real time. The index fingertip position is tracked frame by frame. Drawing is performed by connecting consecutive fingertip positions. The canvas is merged with the live webcam feed.

## 🎯 Applications
Computer Vision mini-project, Human–Computer Interaction (HCI) demonstration, educational OpenCV and MediaPipe project, resume and portfolio project.

## 🔮 Future Enhancements
Gesture-based save and erase, brush size control using finger count, multiple hand support, AI-based handwriting recognition.

## 👩‍💻 Author
Gaanasri (Minu)  
B.Tech – Artificial Intelligence & Data Science

## 📄 License
This project is licensed under the MIT License.

⭐ This project showcases practical skills in computer vision, gesture recognition, and real-time application development.
