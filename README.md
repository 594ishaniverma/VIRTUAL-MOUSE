# 🖱️Virtual Mouse: Touchless Cursor Control

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Hands-orange.svg)](https://google.github.io/mediapipe/)

## 📖 Overview
The AI Virtual Mouse is an advanced, touchless computer interface that allows users to control their system's cursor and execute mouse operations using real-time hand gestures. By leveraging a standard webcam and computer vision algorithms, this system completely eliminates the need for physical hardware, making human-computer interaction more seamless and futuristic.

## ✨ Key Features
* **Real-Time Cursor Tracking:** Maps the movement of the user's index finger directly to the screen's dimensions for smooth, low-latency navigation.
* **Gesture-Based Clicking:** Calculates the spatial distance between specific 3D hand landmarks (e.g., the index finger and thumb) to trigger actions such as left-clicks and double-clicks.
* **Hardware Independent:** Runs entirely via software using any standard integrated or external webcam.
* **No Wearables Required:** Purely computer vision-based; requires no gloves, sensors, or external tracking hardware.

## 🛠️ Technology Stack
* **Python:** Core application logic.
* **OpenCV:** Real-time video capture, frame processing, and visual feedback rendering.
* **MediaPipe Holistic/Hands:** High-fidelity tracking and extraction of 21 3D hand landmarks per frame.
* **PyAutoGUI:** Translates coordinate data into automated OS-level mouse commands.
* **NumPy:** Fast mathematical operations for Euclidean distance calculations (gesture detection).

## 🚀 Installation & Setup

**1. Clone the repository**
```bash
git clone [https://github.com/594ishaniverma/VIRTUAL-MOUSE.git](https://github.com/594ishaniverma/VIRTUAL-MOUSE.git)
cd VIRTUAL-MOUSE