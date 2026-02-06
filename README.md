# VoiceKiMaddat – Secure AI Voice Assistant with Face Recognition

VoiceKiMaddat is a Python-based AI voice assistant** integrated with face recognition security.  
The assistant activates only after authorized face verification**, ensuring personal safety and restricted access.

This project combines Computer Vision, Speech Recognition, and Automation into a single intelligent system.



# Features

# Face Recognition Security
- Camera-based face authentication
- Prevents unauthorized access
- Real-time verification with timeout
- Uses OpenCV / face_recognition library

# Voice Assistant
- Speech recognition (Google Speech API)
- Text-to-speech responses
- Wikipedia search
- Google & YouTube automation
- WhatsApp messaging
- Email sending
- Joke responses

# Online Services
- Live weather updates
- Latest news headlines
- Google search results

# System Utilities
- Battery status
- CPU & RAM usage
- Screenshot capture
- Folder creation
- Time & date queries



# Technologies Used

- Python 3.8+
- OpenCV (opencv-contrib-python)
- face_recognition (dlib)
- SpeechRecognition
- pyttsx3
- PyWhatKit
- Requests
- Wikipedia API
- NewsAPI
- OpenWeatherMap API


# API Keys Setup

# OpenWeatherMap API
1. Visit: https://openweathermap.org/api
2. Create an account
3. Generate an API key
4. Add it in 
WEATHER_API_KEY = "your_api_key"

# News API
1.Visit: https://newsapi.org/
2.Sign up for free
3.Copy API key
NEWS_API_KEY = "your_api_key"


VoiceKiMaddat/
│
├── assistant.py # Main voice assistant
├── train_model.py # Face model training (LBPH)
├── face_model.xml # Trained face model
├── face_data/
│ └── owner.jpg # Authorized user image
├── requirements.txt
└── README.md

# Installation Guide

1️ Clone the Repository
git clone https://github.com/yourusername/VoiceKiMaddat.git
cd VoiceKiMaddat

2 Create Virtual Environment
python -m venv .venv
.venv\Scripts\activate

3 Install Dependencies
pip install -r requirements.txt

4 IMPORTANT (for face recognition)
pip uninstall opencv-python -y
pip install opencv-contrib-python

5 Face Recognition Setup
Step 1: Add Authorized Face  
python face_collection.py
face_data/

Step 2: Train Face Model (LBPH)
python train_model.py

Step 3: Run the Assistant

# Execution Flow:
Camera opens
Face verification starts
If authorized → assistant activates
Voice commands accepted

# Example Voice Commands

Open YouTube
Play song
What is the weather
Tell me news
Take screenshot
Battery status
Send WhatsApp message
Exit

# Common Errors & Fixes
1. cv2.face not found
 Solution: pip install opencv-contrib-python
2. Always says "Access Denied"
   Causes:
      Poor lighting
      Face not centered 
      Threshold too strict
   Solution: if confidence < 120:
3. News API not working
   Free API limitations:
      Limited countries
   Rate limits apply

# Security Disclaimer

This project is created for educational purposes only.
Do not use it for real-world high-security systems.

# Author

Sanjana Mehta
Python | AI | Machine Learning
 mehtasanjana137@gmail.com