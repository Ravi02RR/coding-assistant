import speech_recognition as sr
from .texttospeach import textToSpeech


def getSoundfromUser():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source)
        # set debounce time
        r.pause_threshold = 4
        textToSpeech("Please say something")
        print("Say something!")
        audio = r.listen(source)
        textToSpeech("Processing audio from your microphone.......")
        print("Processing audio from your microphone.......")
        try:
            your_voice = r.recognize_google(audio)
            return your_voice
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand audio")
        except sr.RequestError as e:
            print(
                "Could not request results from Google Speech Recognition service; {0}".format(e))
