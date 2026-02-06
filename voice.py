import pyttsx3
import speech_recognition as sr
import datetime
import os
import wikipedia
import webbrowser
import smtplib
import pywhatkit
import pyjokes
import psutil
import pyautogui
import requests
import time
import cv2




# Initialize Text-to-Speech Engine
e = pyttsx3.init('sapi5')
v = e.getProperty("voices")
e.setProperty("voice", v[0].id)


WEATHER_API_KEY = "845c2dc6d29adfa81a5adb615887a0f4"
NEWS_API_KEY = "9e8f512b1c604d289318fd19328e9d33"

EMAIL_ADDRESS = "youremail@gmail.com"
EMAIL_PASSWORD = "your_app_password"

def speak(audio):
    e.say(audio)
    e.runAndWait()


'''
def face_security():
    model = cv2.face.LBPHFaceRecognizer_create()
    model.read("face_model.xml")

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    cam = cv2.VideoCapture(0)
    speak("Please look at the camera")

    authorized = False
    start = datetime.datetime.now()

    while True:
        ret, frame = cam.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            face = gray[y:y + h, x:x + w]
            face = cv2.resize(face, (200, 200))
            label, confidence = model.predict(face)

            if confidence < 70:
                authorized = True
                cv2.putText(frame, "ACCESS GRANTED", (30, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            else:
                cv2.putText(frame, "UNKNOWN", (30, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

        cv2.imshow("Face Verification", frame)

        if authorized:
            break

        if (datetime.datetime.now() - start).seconds > 10:
            break

        if cv2.waitKey(1) == 27:
            break

        cam.release()
        cv2.destroyAllWindows()
        return authorized
        
    '''


def wishme():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning")
    elif hour >= 12 and hour <= 18:
        speak("Good Afternoon")
    else:
        speak("Good Evening")



def takecommand():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        print("Recognizing....")
        query = recognizer.recognize_google(audio, language="en-in")
        print(f"User said: {query}\n")
    except Exception as e:
        print("Say that again please")
        return "None"

    return query.lower()



def play_song():
    speak("Which song would you like to play?")
    song_name = takecommand()
    if song_name and song_name != "none":
        speak(f"Playing {song_name} on YouTube")
        pywhatkit.playonyt(song_name)

def open_youtube():
    speak("What would you like to watch?")
    video_name = takecommand()
    if video_name and video_name != "none":
        speak(f"Playing {video_name} on YouTube")
        pywhatkit.playonyt(video_name)

def google_search(query):
    speak("Here are the top results from Google:")
    for result in search(query, num_results=5):
        print(result)

def battery_status():
    battery = psutil.sensors_battery()
    speak(f"Battery is at {battery.percent} percent")

def system_usage():
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    speak(f"CPU usage is {cpu} percent and RAM usage is {ram} percent")

def screenshot():
    img = pyautogui.screenshot()
    img.save("screenshot.png")
    speak("Screenshot taken")

def weather():
    speak("Tell me the city name")
    city = takecommand()

    if city == "none":
        speak("I could not understand the city name")
        return

    try:
        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}&appid={WEATHER_API_KEY}&units=metric"
        )

        response = requests.get(url, timeout=5)
        data = response.json()

        if data["cod"] != 200:
            speak("Sorry, I could not find weather information for that city")
            return

        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]

        speak(
            f"The weather in {city} is {description}. "
            f"Temperature is {temp} degree celsius, "
            f"feels like {feels_like} degree, "
            f"humidity is {humidity} percent."
        )

    except requests.exceptions.RequestException:
        speak("Weather service is currently unavailable. Please try again later.")


def news():
    try:
        url = (
            f"https://newsapi.org/v2/top-headlines"
            f"?country=in&apiKey={NEWS_API_KEY}"
        )

        response = requests.get(url, timeout=5)
        data = response.json()

        if data["status"] != "ok":
            speak("Sorry, I am unable to fetch the news right now")
            return

        speak("Here are the top headlines")

        for i, article in enumerate(data["articles"][:5], start=1):
            speak(f"News {i}")
            speak(article["title"])

    except requests.exceptions.RequestException:
        speak("News service is currently unavailable")

def offline_response(query):
    if "weather" in query:
        speak("I need internet to check the weather")
    elif "news" in query:
        speak("I need internet access to fetch news")
    else:
        speak("This feature requires internet connection")


def send_email(to, content):
    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
    server.sendmail(EMAIL_ADDRESS, to, content)
    server.quit()





if __name__ == "__main__":
    # if not face_security():
    #     speak("Access denied. Unauthorized user.")
    #     exit()
    # speak("Access granted. Assistant activated.")

    wishme()
    while True:
        query = takecommand()


        if 'wikipedia' in query:
            speak("Searching Wikipedia....")
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to Wikipedia")
            print(results)
            speak(results)

        elif "open youtube" in query:
            open_youtube()



        elif "open google" in query:
            webbrowser.open("https://www.google.com")

        elif "open hu" in query:
            webbrowser.open("https://huroorkee.ac.in/")

        elif "open stackoverflow" in query:
            webbrowser.open("https://stackoverflow.com")

        elif "play song" in query:
            play_song()

        elif "time please" in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Sir, the time is {strTime}")
            print(f"Sir, the time is {strTime}")

        elif "google search" in query:
            query = query.replace("google search", "").strip()
            google_search(query)

        elif "time" in query:
            speak(datetime.datetime.now().strftime("%H:%M:%S"))

        elif "battery" in query:
            battery_status()

        elif "system usage" in query:
            system_usage()

        elif "screenshot" in query:
            screenshot()

        elif "joke" in query:
            speak(pyjokes.get_joke())

        elif "weather" in query:
            weather()

        elif "news" in query:
            news()

        elif "send whatsapp message" in query:
            speak("Tell number")
            number = input("Enter number: ")
            speak("Tell message")
            msg = takecommand()
            pywhatkit.sendwhatmsg_instantly(number, msg)

        elif "create folder" in query:
            speak("Folder name?")
            name = takecommand()
            os.mkdir(name)
            speak("Folder created")

        elif "who are you" in query:
            speak("I am your Python voice assistant")


        elif "exit" in query or "i am done" in query:
            speak("Goodbye. Have a great day!")
            break
