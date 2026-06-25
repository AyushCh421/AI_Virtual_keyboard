# 🤖 AI Virtual Keyboard using MediaPipe & OpenCV

<p align="center">
  <b>A real-time touchless virtual keyboard powered by Computer Vision and AI-assisted text processing.</b>
</p>

<p align="center">
Python • OpenCV • MediaPipe • CVZone • TextBlob
</p>

---

## 📌 Overview

AI Virtual Keyboard is a real-time gesture-controlled typing system that enables users to type without touching a physical keyboard. The application uses a webcam to detect hand movements and interprets pinch gestures as key presses. Along with gesture-based typing, it provides intelligent features such as autocorrection, predictive word suggestions, Caps Lock support, and real-time typing speed analysis.

The project demonstrates the integration of **Computer Vision**, **Human-Computer Interaction (HCI)**, and **Natural Language Processing (NLP)** into an interactive desktop application.

---

## ✨ Features

* ✅ Real-time hand tracking using **MediaPipe**
* ✅ Gesture-based typing using **pinch detection**
* ✅ Virtual **QWERTY keyboard**
* ✅ AI-powered **autocorrection**
* ✅ Predictive **word suggestions**
* ✅ **Caps Lock** support
* ✅ **Backspace**, **Enter**, and **Clear** functionality
* ✅ Real-time **Words Per Minute (WPM)** tracking
* ✅ Modular and easy-to-maintain project structure

---

## 🛠 Tech Stack

| Technology | Purpose                        |
| ---------- | ------------------------------ |
| Python     | Core Programming Language      |
| OpenCV     | Computer Vision & UI Rendering |
| MediaPipe  | Hand Landmark Detection        |
| CVZone     | Hand Tracking Utilities        |
| TextBlob   | Autocorrection                 |
| NumPy      | Numerical Operations           |

---

## 🚀 Highlights

* Touchless typing through webcam-based gesture recognition
* Real-time hand landmark detection using MediaPipe
* AI-assisted text correction
* Predictive word suggestion system
* Dynamic keyboard state management (Caps Lock)
* Typing analytics through WPM monitoring
* Clean and modular software architecture

---

## ⚙️ How It Works

```text
                Webcam
                   │
                   ▼
        Capture Live Video Frames
                   │
                   ▼
      MediaPipe detects 21 Hand Landmarks
                   │
                   ▼
     Index Finger Hovers over Virtual Key
                   │
                   ▼
      Thumb + Index Pinch Gesture Detected
                   │
                   ▼
          Key Press Registered
                   │
                   ▼
     Update Typed Text in Real Time
                   │
         ┌─────────┴─────────┐
         ▼                   ▼
 AI Autocorrection     Word Suggestions
         │                   │
         └─────────┬─────────┘
                   ▼
         Display Updated Output
```

---

## 📁 Project Structure

```text
AI_Virtual_keyboard/
│
├── assets/
│   └── hand_landmarker.task
│
├── demo/
│   └── demo.mp4
│
├── screenshots/
│   ├── keyboard_ui.png
│   ├── word_suggestions.png
│   └── features_demo.png
│
├── auto_correct.py
├── text_utils.py
├── main.py
├── gesture_analysis.ipynb
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📸 Screenshots

### 🖥️ Virtual Keyboard Interface

<p align="center">
<img src="screenshots/Keyboard_ui.png" width="850">
</p>

---

### 💡 Predictive Word Suggestions

<p align="center">
<img src="screenshots/word_suggestions.png" width="850">
</p>

---

### 🚀 Gesture Detection & Typing Analytics

<p align="center">
<img src="screenshots/features_demo.png" width="850">
</p>

---

## 🎥 Demo

A demonstration video will be uploaded soon.

The application supports:

* Gesture-based typing
* AI-assisted autocorrection
* Predictive word suggestions
* Caps Lock mode
* WPM tracking
* Real-time hand tracking

---

## 💻 Installation

### Clone the repository

```bash
git clone https://github.com/AyushCh421/AI_Virtual_keyboard.git
```

### Move into the project directory

```bash
cd AI_Virtual_keyboard
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python main.py
```

---

## 📊 Gesture Analysis

The repository also includes a Jupyter Notebook (`gesture_analysis.ipynb`) that analyzes pinch-distance values used for gesture recognition.

The notebook covers:

* Pinch Distance Distribution
* Gesture Threshold Selection
* Statistical Analysis
* Visualization of Press vs No-Press Gestures

---

## 🔮 Future Improvements

* Voice typing integration
* Transformer-based autocorrection
* Multi-language keyboard layouts
* Personalized user dictionary
* Gesture customization
* Custom keyboard themes
* Improved prediction using language models

---

## 🙏 Acknowledgements

This project makes use of the following open-source libraries:

* MediaPipe
* OpenCV
* CVZone
* TextBlob
* NumPy

Special thanks to the developers and maintainers of these libraries for making this project possible.

---

## 👨‍💻 Author

**Ayush Chauhan**

B.Tech, Computer Science & Engineering
National Institute of Technology Sikkim

**GitHub:** https://github.com/AyushCh421

---

## 📄 License

This project is licensed under the MIT License.


