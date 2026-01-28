import google.generativeai as genai
import speech_recognition as sr
import pyttsx3
import webbrowser
import os
import datetime
import pyautogui
import time
from dotenv import load_dotenv

# --- 1. SETUP THE BRAIN (GEMINI) ---
load_dotenv()  # Load the secret .env file

API_KEY = os.getenv("GENAI_API_KEY") # Get the key safely

if not API_KEY:
    print("Error: API Key not found. Did you create the .env file?")
    exit()

genai.configure(api_key=API_KEY)

# We use the 'flash' model because it's fast
model = genai.GenerativeModel('gemini-flash-latest')

def speak(text):
    """J.A.R.V.I.S. speaks the text"""
    # 1. Clean the text
    clean_text = text.replace("*", "").replace("#", "")
    print(f"J.A.R.V.I.S.: {clean_text}")

    # 2. Force a fresh connection to the speakers every time
    # (This fixes the 'silent after one sentence' bug)
    engine = pyttsx3.init()
    engine.say(clean_text)
    engine.runAndWait()


def listen():
    """Listens to microphone and returns text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        # Helps if you have a fan running or background noise
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source)
            text = r.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except sr.UnknownValueError:
            return None
        except sr.RequestError:
            print("System offline.")
            return None


# --- 3. MAIN LOOP ---
if __name__ == "__main__":
    speak("System online. Ready for commands.")

while True:
    user_input = listen()

    if user_input:
        command = user_input.lower()

        # --- COMMANDS SECTION ---
        if "stop" in command or "exit" in command:
            speak("Shutting down. Goodbye, sir.")
            break

        # --- 1. COMPLEX COMMANDS (Specific Actions) ---

        # Dictation Mode
        elif "open notepad and write" in command:
            note_text = command.replace("open notepad and write", "").strip()
            speak("Opening Notepad and writing that down, sir.")
            os.system("notepad")
            time.sleep(1)
            pyautogui.typewrite(note_text)
            continue

        # YouTube Search
        elif "open youtube and search for" in command:
            search_term = command.replace("open youtube and search for", "").strip()
            speak(f"Searching YouTube for {search_term}")
            url = f"https://www.youtube.com/results?search_query={search_term}"
            webbrowser.open(url)
            continue

        # Google Search
        elif "open google and search for" in command:
            search_term = command.replace("open google and search for", "").strip()
            speak(f"Searching Google for {search_term}")
            url = f"https://www.google.com/search?q={search_term}"
            webbrowser.open(url)
            continue

        # --- 2. SYSTEM CONTROL (Hardware) ---
        elif "volume up" in command:
            speak("Turning volume up.")
            for i in range(5):
                pyautogui.press("volumeup")
            continue

        elif "volume down" in command:
            speak("Turning volume down.")
            for i in range(5):
                pyautogui.press("volumedown")
            continue

        elif "mute" in command or "quiet" in command:
            speak("Muting audio.")
            pyautogui.press("volumemute")
            continue

        elif "take a screenshot" in command:
            speak("Capturing screen now.")
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            file_name = f"screenshot_{timestamp}.png"
            pyautogui.screenshot(file_name)
            speak("Screenshot saved.")
            continue

        elif "minimize windows" in command or "hide everything" in command:
            speak("Minimizing windows.")
            pyautogui.hotkey("win", "d")
            continue

        # --- 3. SYSTEM AWARENESS ---
        elif "what time is it" in command:
            current_time = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"The time is {current_time}")
            continue

        elif "what is today's date" in command or "what day is it" in command:
            today = datetime.datetime.now().strftime("%B %d, %Y")
            speak(f"Today is {today}")
            continue

        # --- 4. BASIC COMMANDS (Generic Opens) ---
        elif "open youtube" in command:
            speak("Opening YouTube.")
            webbrowser.open("https://www.youtube.com")
            continue

        elif "open google" in command:
            speak("Opening Google.")
            webbrowser.open("https://www.google.com")
            continue

        elif "open notepad" in command:
            speak("Opening Notepad.")
            os.system("notepad")
            continue

        # --- 5. AI SECTION (The Fallback) ---
        # If none of the commands above matched, we ask Gemini
        try:
            response = model.generate_content(user_input + " (Keep the answer short)")
            speak(response.text)
        except Exception as e:
            speak("I am having trouble connecting to the server.")
            print(e)