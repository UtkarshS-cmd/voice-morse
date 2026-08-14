import speech_recognition as sr
from speech_recognition import UnknownValueError, RequestError
import serial
import time

# Arduino connection
arduino = None
try:
    arduino = serial.Serial("COM7", 9600)
    time.sleep(2)
    print("✅ Arduino connected on COM3")
except serial.SerialException as e:
    print(f"⚠️ Arduino not found: {e}")
    print("Continuing without Arduino...")

# Morse dictionary
MORSE = {
    "A": ".-",
    "B": "-...",
    "C": "-.-.",
    "D": "-..",
    "E": ".",
    "F": "..-.",
    "G": "--.",
    "H": "....",
    "I": "..",
    "J": ".---",
    "K": "-.-",
    "L": ".-..",
    "M": "--",
    "N": "-.",
    "O": "---",
    "P": ".--.",
    "Q": "--.-",
    "R": ".-.",
    "S": "...",
    "T": "-",
    "U": "..-",
    "V": "...-",
    "W": ".--",
    "X": "-..-",
    "Y": "-.--",
    "Z": "--..",
    "0": "-----",
    "1": ".----",
    "2": "..---",
    "3": "...--",
    "4": "....-",
    "5": ".....",
    "6": "-....",
    "7": "--...",
    "8": "---..",
    "9": "----.",
}


def text_to_morse(text):

    result = []

    for word in text.upper().split():

        letters = []

        for char in word:

            if char in MORSE:
                letters.append(MORSE[char])

        result.append(" ".join(letters))

    return " / ".join(result)


# Speech recognition
recognizer = sr.Recognizer()

text = None

# Test mode (set to True for quick testing with text input)
TEST_MODE = False

if TEST_MODE:
    text = input("🧪 TEST MODE - Enter text to convert to Morse: ")

else:
    try:
        with sr.Microphone() as source:

            print("🎤 Listening for your voice...")
            print("─" * 50)

            recognizer.adjust_for_ambient_noise(source)

            audio = recognizer.listen(source)

        print("Processing audio...")

        text = recognizer.recognize_google(audio)

        print("─" * 50)
        print("📝 You said: " + text)
        print("─" * 50)

    except AttributeError as e:
        print("\n❌ PyAudio is not installed!")
        print("To use voice input, you need to use Python 3.11 or 3.12:")
        print("  1. Create new venv: python -3.12 -m venv .venv-3.12")
        print("  2. Activate: .venv-3.12\\Scripts\\Activate.ps1")
        print("  3. Install: pip install SpeechRecognition PyAudio pyserial")
        print("  4. Run: python voice_morse.py")
        text = None

    except UnknownValueError:
        print("❌ Could not understand your voice. Please speak clearly and try again.")
        text = None

    except RequestError as e:
        print(f"❌ Speech recognition error: {e}")
        text = None

    except KeyboardInterrupt:
        print("\n⚠️ Interrupted by user.")
        text = None

if text:

    morse = text_to_morse(text)

    print("\n🔡 Converting to Morse code...")
    print("═" * 50)
    print("📡 Morse Code: " + morse)
    print("═" * 50)

    # Send Morse to Arduino
    if arduino:
        arduino.write((morse + "\n").encode())
        print("💡 ✅ Morse sent to Arduino successfully!")
    else:
        print("⚠️ Arduino not connected")
        print("   (Morse code would be sent to COM7)")
