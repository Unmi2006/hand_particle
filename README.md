✋ Hand Gesture Particle Effect System

An interactive computer vision project that creates real-time particle effects using hand gestures.
Move your hand in front of the camera and generate stunning particle trails dynamically!

Built using Python + OpenCV + MediaPipe + Pygame.

🚀 Features

✨ Real-time hand tracking
✨ Index finger controlled particle emission
✨ Smooth glowing particle animation
✨ Adjustable particle size & color
✨ FPS optimized rendering
✨ Works with any webcam

🛠️ Technologies Used

🐍 Python 3.10+

📷 OpenCV

✋ MediaPipe

🎮 Pygame

🔢 NumPy

📦 Installation Guide
1️⃣ Clone Repository
git clone https://github.com/yourusername/hand-particle-effect.git
cd hand-particle-effect
2️⃣ Create Virtual Environment (Recommended)
python -m venv hand_env
hand_env\Scripts\activate
3️⃣ Install Dependencies
pip install opencv-python mediapipe pygame numpy

If sounddevice error occurs:

pip install sounddevice
▶️ How to Run
python main.py

Make sure your webcam is connected.

🎮 Controls
Gesture	Action
Move Index Finger	Generate particles
Close Hand	Stop particles
Press Q	Quit program
🧠 How It Works

MediaPipe detects hand landmarks.

Index fingertip coordinates are tracked.

Particles are generated at fingertip location.

Pygame renders animated particle physics.

Old particles fade out smoothly.

📁 Project Structure
hand-particle-effect/
│
├── main.py
├── particles.py
├── requirements.txt
└── README.md
🔥 Future Improvements

🎨 Multiple particle colors

🌈 Fire / Spark / Magic modes

🖐️ Multi-hand tracking

🎵 Sound reactive particles

🌐 Convert into web app

🐛 Common Errors & Fix
❌ "util is undefined"

Install missing library:

pip install pynput
❌ Camera Not Detected

Change camera index:

cap = cv2.VideoCapture(1)
