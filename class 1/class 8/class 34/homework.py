import asyncio
import os
from googletrans import Translator
from gtts import gTTS
import pygame
import speech_recognition as sr


def speak(text, language='en'):
  # Generate audio in the target language
  tts = gTTS(text=text, lang=language, slow=False)
  filename = 'temp_speech.mp3'
  tts.save(filename)

  # Play the audio using pygame
  pygame.mixer.init()
  pygame.mixer.music.load(filename)
  pygame.mixer.music.play()

  # Wait until the audio finishes playing
  while pygame.mixer.music.get_busy():
    pygame.time.Clock().tick(10)

  # Clean up and delete the temporary file
  pygame.mixer.music.unload()
  pygame.mixer.quit()
  if os.path.exists(filename):
    os.remove(filename)


def speech_to_text():
  recognizer = sr.Recognizer()
  with sr.Microphone() as source:
    print('Please speak now in English.....')
    audio = recognizer.listen(source)
  try:
    print('Recognizing Speech.....')
    text = recognizer.recognize_google(audio, language='en')
    print('You said: {}'.format(text))
    return text
  except sr.UnknownValueError:
    print('❌ Could not understand the audio')
  except sr.RequestError as e:
    print(f'API error; {e}')
  return ''


async def translate_text(text, target_language='es'):
  async with Translator() as translator:
    translation = await translator.translate(text, dest=target_language)
    print(f'Translated text: {translation.text}')
    return translation.text


def display_language_options():
  print('Available translation languages are......')
  print('1. Hindi (hi)')
  print('2. Tamil (ta)')
  print('3. Telugu (te)')
  print('4. Kannada (kn)')
  print('5. Malayalam (ml)')
  print('6. Bengali (bn)')
  print('7. Gujarati (gu)')
  print('8. Punjabi (pa)')

  choice = input(
      'Please select the translated language by entering the corresponding'
      ' number(1-8): '
  )
  language_dict = {
      '1': 'hi',
      '2': 'ta',
      '3': 'te',
      '4': 'kn',
      '5': 'ml',
      '6': 'bn',
      '7': 'gu',
      '8': 'pa',
  }
  return language_dict.get(choice, 'es')


async def main():
  target_language = display_language_options()
  original_text = speech_to_text()
  if original_text:
    translated_text = await translate_text(
        original_text, target_language=target_language
    )
    # Pass target_language here instead of 'en'
    speak(translated_text, language=target_language)
    print('Translation spoken out!')


if __name__ == '__main__':
  asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
  asyncio.run(main())
