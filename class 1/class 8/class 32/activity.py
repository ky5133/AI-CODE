import os
import time
import tempfile
import speech_recognition as sr
from deep_translator import GoogleTranslator, MyMemoryTranslator
from deep_translator.exceptions import TooManyRequests
from gtts import gTTS
import pygame

# name: (google/gTTS code, MyMemory code)
LANGUAGES = {
    '1': ('Hindi',     'hi', 'hi-IN'),
    '2': ('Tamil',     'ta', 'ta-IN'),
    '3': ('Telugu',    'te', 'te-IN'),
    '4': ('Malayalam', 'ml', 'ml-IN'),
    '5': ('Kannada',   'kn', 'kn-IN'),
    '6': ('Bengali',   'bn', 'bn-IN'),
    '7': ('Marathi',   'mr', 'mr-IN'),
    '8': ('Gujarati',  'gu', 'gu-IN'),
}


def speak(text, language='en'):
    """Speak text in the given language (needs internet)."""
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        path = f.name
    try:
        gTTS(text=text, lang=language).save(path)
        pygame.mixer.init()
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
    except Exception as e:
        print(f"❌ Could not speak the text: {e}")
    finally:
        try:
            pygame.mixer.music.unload()
            pygame.mixer.quit()
        except Exception:
            pass
        if os.path.exists(path):
            os.remove(path)


def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Adjusting for background noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        print("Please speak now in English...")
        try:
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=15)
        except sr.WaitTimeoutError:
            print("❌ No speech detected.")
            return ""

    try:
        print("🔎 Recognizing speech...")
        text = recognizer.recognize_google(audio, language='en-US')
        print(f"✅ You said: {text}")
        return text
    except sr.UnknownValueError:
        print("❌ Sorry, I could not understand the audio.")
    except sr.RequestError as e:
        print(f"❌ API request error: {e}")
    return ""


def translate_text(text, google_code, mymemory_code):
    translated = None

    # Try Google up to 3 times
    for attempt in range(3):
        try:
            translated = GoogleTranslator(source='en', target=google_code).translate(text)
            break
        except TooManyRequests:
            print(f"⚠️ Google blocked the request, retrying ({attempt + 1}/3)...")
            time.sleep(2 * (attempt + 1))
        except Exception as e:
            print(f"⚠️ Google translation error: {e}")
            break

    # Fallback to MyMemory (needs regional codes like bn-IN)
    if not translated:
        try:
            print("Trying fallback translator (MyMemory)...")
            translated = MyMemoryTranslator(source='en-GB', target=mymemory_code).translate(text)
        except Exception as e:
            print(f"❌ Translation failed: {e}")
            print("👉 Both services failed. Try a mobile hotspot or turn off any VPN.")
            return ""

    print(f"✅ Translated Text: {translated}")
    return translated


def choose_language():
    print("Available languages:")
    for key, (name, g_code, _) in LANGUAGES.items():
        print(f"{key}. {name} ({g_code})")

    while True:
        choice = input("Please select the target language number (1-8): ").strip()
        if choice in LANGUAGES:
            name, g_code, mm_code = LANGUAGES[choice]
            return g_code, mm_code
        print("Invalid choice, please try again.")


def main():
    google_code, mymemory_code = choose_language()
    original_text = speech_to_text()

    if original_text:
        translated_text = translate_text(original_text, google_code, mymemory_code)
        if translated_text:
            speak(translated_text, language=google_code)
            print("Translation spoken out.")


if __name__ == "__main__":
    main()