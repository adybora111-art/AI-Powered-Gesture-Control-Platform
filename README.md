# AI Powered Gesture Control Platform

A real-time computer vision application that uses hand gestures to control Windows volume and screen brightness.

## Features

* Real-time hand tracking using MediaPipe
* Gesture recognition using 21 hand landmarks
* Windows volume control through hand gestures
* Screen brightness control
* Activity logging with SQLite
* Modern GUI dashboard using CustomTkinter
* Real-time camera feed with AI hand skeleton

## Technologies Used

* Python
* OpenCV
* MediaPipe
* CustomTkinter
* SQLite
* Pycaw
* Screen Brightness Control


## Supported Gestures

| Gesture | Recognition | Action |
|---|---|---|
| Index Finger | Volume Control | Controls system volume |
| Index + Middle Finger | Brightness Control | Controls screen brightness |
| Fist | Mute | Recognized, but mute action is not currently connected |
| Open Palm | Open Palm | Gesture recognized without a system action |

## Current Limitations

- Gesture recognition and system actions are handled separately.
- Unsupported or unassigned gestures do not trigger system controls.
- Gesture accuracy may vary depending on lighting and camera quality.
- ## Installation

1. Clone the repository:

   git clone https://github.com/adybora111-art/AI-Powered-Gesture-Control-Platform.git

2. Navigate to the project directory:

   cd AI-Powered-Gesture-Control-Platform

3. Install dependencies:

   pip install -r requirements.txt

4. Run the application:

   python main.py

## System Requirements

- Windows
- Python
- Webcam

## Future Improvements

* Screenshot Gesture
* Media Controller
* Export Logs
* Voice Commands

## Author

Aditya Singh
