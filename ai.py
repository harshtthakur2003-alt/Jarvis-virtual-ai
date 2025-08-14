
import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi ="d093053d72bc40248998159804e0e67d"
def speak_old(text):
    engine.say(text)
    engine.runAndWait()
def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')

# Initialize pygame mixer
    pygame.mixer.init()

# Load the mp3 file
    pygame.mixer.music.load('temp.mp3')

# Play the mp3 file
    pygame.mixer.music.play()

# Keep the program running until the music finishes
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")

def aiprocess(command):
  client = OpenAI(api_key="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"
  )
  response = client.chat.completions.create(
    model="gpt-3.5-turbo",  # or "gpt-4" if you have access
    messages=[
        {"role": "system", "content": "You are a virtual assistant named Jarvis, skilled in general tasks like Alexa and Google cloud. Give short responses please"},
        {"role": "user", "content": command}
    ]
    )

  return(response.choices[0].message["content"])
def processcommand(c):
        if "open google" in c.lower():
            webbrowser.open("https://google.com")
        elif "open facebook" in c.lower():
            webbrowser.open("https://facebook.com")
        elif "open instagram" in c.lower():
            webbrowser.open("https://instagram.com")
        elif "open youtube" in c.lower():
            webbrowser.open("https://youtube.com")
        elif "open code with harry" in c.lower():
            webbrowser.open("https://www.codewithharry.com")
        elif "open live" in c.lower():
            webbrowser.open("https://www.pw.live")
        elif "open assistant" in c.lower():
            webbrowser.open("https://chat.openai.com")
        elif c.lower().startswith("play"):
            song= c.lower().replace("play","").strip()
            link = musiclibrary.music[song]
            webbrowser.open(link)
        elif "news" in c.lower():
            r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi} ")
            if r.status_code==200:
            #parse the articles
              data = r.json()
            #extract the articles
              articles = data.get('articles', [])
            #print the headlines
              for article in articles:
                speak(article['title'])

        else:
            output = aiprocess(c)
            speak(output)
            
  
if __name__ == "__main__":
    speak("Initializing Jarvis.....")
    while True:
  #Listen for the word "jarvis"
  #obtain audio from the microphone
     r = sr.Recognizer()
     print("recognition....")
    

# recognize speech using Sphinx
     try:
        with sr.Microphone() as source:
            print("listening....")
            audio = r.listen(source, timeout=4, phrase_time_limit=3)
                  
        word  = r.recognize_google(audio)
        if word.lower() in ["jarvis" , "jarrvis", "jaarvishh", "jarviss", "jaarviss", "jjarvis" , "jarviiss"]:
          speak("yes sir")
          with sr.Microphone() as source:
             print("jarvis Active....")
             audio = r.listen(source)
             r.pause_threshold = 1
             r.energy_threshold = 300

                  
             command  = r.recognize_google(audio)
             processcommand(command)
            
     except  Exception as e:
                print(" error; {0}".format(e)) 