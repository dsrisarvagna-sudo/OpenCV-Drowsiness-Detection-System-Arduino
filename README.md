# OpenCV-Drowsiness-Detection-System-Arduino
This project is a real-time Driver Drowsiness Detection System developed using Python, OpenCV, and Arduino. The system continuously monitors the driver's face and eyes through a webcam. If the driver's eyes remain closed for a specific duration, the system identifies a drowsiness condition and triggers safety measures.

Features
Real-time face detection using Haar Cascade Classifier
Eye detection and monitoring using OpenCV
Drowsiness detection based on eye closure duration
Arduino-based hardware control
Automatic motor stop simulation
LED and buzzer alert system
Low-cost prototype inspired by modern vehicle safety systems
Technologies Used
Python 3.10
OpenCV
Haar Cascade Classifiers
Arduino Uno
Serial Communication (PySerial)
DC Motor
Relay Module
LED
Buzzer
Working Principle
Webcam captures live video feed.
OpenCV detects the driver's face and eyes.
The system monitors eye closure duration.
If eyes remain closed beyond a threshold:
"SLEEP ALERT" is displayed.
Arduino receives a signal via serial communication.
Motor stops.
LED and buzzer are activated.
When eyes reopen:
System returns to normal state.
Motor resumes operation.
Applications
Driver safety systems
Smart transportation
Accident prevention
Automotive safety research
Computer vision and embedded systems projects
Future Improvements
MediaPipe Face Mesh integration
Eye Aspect Ratio (EAR) based detection
Mobile notifications
GPS emergency alert system
Deep learning based drowsiness detection


