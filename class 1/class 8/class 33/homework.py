import speech_recognition as sr
import pyttsx3
from datetime import datetime

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.setProperty('rate', 150)  
    engine.say(text)
    engine.runAndWait()

def get_audio():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        audio = r.listen(source) 
        try:
            command = r.recognize_google(audio)
            print(f"✅ You said: {command}")

            return command.lower()

        except sr.UnknownValueError:
            print("could not understand audio")
        except sr.RequestError as e:

            print(f"❌ API Error: {e}")

    return ""    

def respond_to_command(command):

    if "hello" in command:

        speak("Hi there! How can I help you today?")

    elif "your name" in command:
        speak("I am your Python voice assistant.")
    elif "time" in command:
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        exit()
        speak("Goodbye!")
        return False
    elif "date" in command:
        today = datetime.now().strftime("%Y-%m-%d")
        speak(f"Today's date is {today}")
    elif "do you know me" in command:
        speak("You are my maker, and u r my boss, and I think your name is Kyra")  
    elif "colour" in command:
        speak("Your favourite color is Purple")  
    else:
         speak("I'm not sure how to help with that.")
         return True

def main():
    speak("voice assistant activated. How can I help you?")
    while True:
        command = get_audio()
        if not respond_to_command(command):
            break
if __name__ == "__main__":
    main()        