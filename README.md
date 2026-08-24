# AI-Driven Gesture-Based LED Control System

A computer vision-based system that uses **hand gesture recognition** to control an LED through an Arduino. The system captures hand movements through a webcam, detects hand landmarks using **MediaPipe**, interprets the detected finger gestures, and sends control commands to the microcontroller.

## Overview

This project combines **Artificial Intelligence, Computer Vision, and Embedded Systems** to create a touch-free LED control interface.

Instead of using a physical switch, the user can control the LED using predefined hand/finger gestures detected through a camera.

### Key Technologies

* **Python**
* **OpenCV**
* **MediaPipe**
* **Arduino**
* **Computer Vision**
* **Hand Gesture Recognition**

## How It Works

The system follows a simple pipeline:

```text
Webcam
   ↓
Video Frame Capture
   ↓
OpenCV
   ↓
MediaPipe Hand Landmark Detection
   ↓
Gesture Interpretation
   ↓
Control Command
   ↓
Arduino
   ↓
LED
```

1. The webcam continuously captures video frames.
2. OpenCV processes the incoming frames.
3. MediaPipe detects the user's hand and identifies its landmarks.
4. The Python program analyzes the detected landmarks to determine the corresponding gesture.
5. Based on the recognized gesture, a control command is generated.
6. The command is transmitted to the Arduino.
7. The Arduino controls the LED accordingly.

## Features

* Real-time hand detection through a webcam
* AI-based hand landmark tracking
* Finger/hand gesture recognition
* Touch-free LED control
* Python-based computer vision processing
* Arduino-based hardware control
* Simple and intuitive human-computer interaction

## Project Structure

```text
AI-Driven-Gesture-Based-LED-Control/
│
├── pyem.py
├── hand_landmarker.task
└── README.md
```

### File Description

| File                   | Description                                                                                                        |
| ---------------------- | ------------------------------------------------------------------------------------------------------------------ |
| `pyem.py`              | Main Python program responsible for camera input, hand landmark detection, gesture interpretation, and LED control |
| `hand_landmarker.task` | MediaPipe hand landmark model used for hand tracking                                                               |
| `README.md`            | Project documentation                                                                                              |

## Requirements

### Software

* Python 3.x
* OpenCV
* MediaPipe
* Arduino IDE
* Git

### Hardware

* Arduino board
* LED
* Resistor
* Jumper wires
* USB cable
* Computer/Laptop with webcam

## Python Dependencies

Install the required Python libraries using:

```bash
pip install opencv-python
pip install mediapipe
```

## Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Kritikaaarora/AI-Driven-Gesture-Based-LED-Control.git
```

Navigate into the project directory:

```bash
cd AI-Driven-Gesture-Based-LED-Control
```

### 2. Install Dependencies

```bash
pip install opencv-python mediapipe
```

### 3. Connect the Hardware

Connect the LED to the Arduino according to the pin configuration used in the Python/Arduino implementation.

Make sure the Arduino is connected to the computer through USB.

### 4. Run the Python Program

```bash
python pyem.py
```

The webcam should open and begin detecting the user's hand.

Perform the supported gestures to control the LED.

## Gesture Recognition

The system uses hand landmark positions to identify finger/hand states.

MediaPipe provides a set of hand landmarks that allow the program to analyze the position of individual fingers and determine the gesture being performed.

This makes the system more flexible than traditional button-based LED control.

## Computer Vision Pipeline

The computer vision component can be summarized as:

```text
Camera Input
     ↓
Frame Processing
     ↓
Hand Detection
     ↓
Landmark Extraction
     ↓
Finger State Analysis
     ↓
Gesture Recognition
```

The recognized gesture is then converted into a control signal for the Arduino.

## Applications

The concept can be extended beyond LED control to various touchless interfaces, including:

* Smart home control
* Touchless switches
* Human-computer interaction
* Assistive technology
* Gesture-controlled IoT systems
* Robotic control interfaces
* Interactive installations

## Future Improvements

Potential improvements include:

* Support for multiple LEDs and appliances
* Recognition of a larger set of gestures
* Wireless communication between Python and the microcontroller
* Integration with IoT platforms
* Improved gesture classification using machine learning
* Addition of a graphical user interface
* Support for multiple hand gestures simultaneously

## Learning Outcomes

Through this project, the following concepts were explored:

* Computer vision fundamentals
* Hand landmark detection
* Gesture recognition
* Real-time video processing
* Python-embedded system communication
* Arduino-based hardware control
* Human-computer interaction

## Author

**Kritika Arora**

B.Tech — Electronics & Communication Engineering

---

⭐ If you found this project interesting, feel free to explore the repository and experiment with different gestures and hardware controls.
