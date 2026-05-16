import os
import time
import webbrowser
import pyautogui
import pyperclip

# FIX FOR APPLE SILICON MAC
os.environ["PATH"] += ":/opt/homebrew/bin"

import speech_recognition as sr
from groq import Groq
from dotenv import load_dotenv

# LOAD ENV
load_dotenv()

# GROQ CLIENT
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# SPEAK FUNCTION
def speak(text):

    print("AI:", text)

    # MAC VOICE
    os.system(f'say "{text}"')

# SPEECH RECOGNIZER
recognizer = sr.Recognizer()

# START MESSAGE
speak("Hey Dude AI Activated")

# MAIN LOOP
while True:

    try:

        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

            audio = recognizer.listen(
                source
            )

            text = recognizer.recognize_google(
                audio
            )

            print("YOU:", text)

            command = text.lower()

            # STOP AI
            if "stop" in command:

                speak("Goodbye Boss")

                break

            # OPEN ANY APP
            elif "open" in command:

                app_name = command.replace(
                    "open",
                    ""
                ).strip()

                speak(
                    f"Opening {app_name}"
                )

                os.system(
                    f'open -a "{app_name}"'
                )

            # SEARCH GOOGLE
            elif "search google" in command:

                query = command.replace(
                    "search google",
                    ""
                )

                speak(
                    f"Searching Google for {query}"
                )

                webbrowser.open(
                    f"https://www.google.com/search?q={query}"
                )

            # SEARCH YOUTUBE
            elif "search youtube" in command:

                query = command.replace(
                    "search youtube",
                    ""
                )

                speak(
                    f"Searching YouTube for {query}"
                )

                webbrowser.open(
                    f"https://www.youtube.com/results?search_query={query}"
                )

            # WHATSAPP MESSAGE
            elif "message" in command:

                try:

                    # ASK CONTACT
                    speak(
                        "Kisko message karna hai"
                    )

                    with sr.Microphone() as source:

                        recognizer.adjust_for_ambient_noise(
                            source,
                            duration=1
                        )

                        audio = recognizer.listen(
                            source
                        )

                        contact = recognizer.recognize_google(
                            audio
                        )

                    print("CONTACT:", contact)

                    # ASK MESSAGE
                    speak(
                        "Kya message bhejna hai"
                    )

                    with sr.Microphone() as source:

                        recognizer.adjust_for_ambient_noise(
                            source,
                            duration=1
                        )

                        audio = recognizer.listen(
                            source
                        )

                        user_message = recognizer.recognize_google(
                            audio
                        )

                    print("MESSAGE:", user_message)

                    # CONVERT TO HINGLISH
                    completion = client.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[
                            {
                                "role": "system",
                                "content": """
Convert every message into short natural Hinglish.

Examples:
- Hello how are you
→ hello bhai kaise ho

- क्या कर रहे हो
→ kya kar rahe ho

- I am busy
→ mai busy hu
"""
                            },
                            {
                                "role": "user",
                                "content": user_message
                            }
                        ]
                    )

                    final_message = completion.choices[0].message.content

                    print("FINAL MESSAGE:", final_message)

                    speak(
                        f"Sending message to {contact}"
                    )

                    # OPEN WHATSAPP
                    os.system(
                        "open -a 'WhatsApp'"
                    )

                    time.sleep(4)

                    # SEARCH CONTACT
                    pyautogui.hotkey(
                        "command",
                        "f"
                    )

                    time.sleep(1)

                    pyperclip.copy(
                        contact
                    )

                    pyautogui.hotkey(
                        "command",
                        "v"
                    )

                    time.sleep(2)

                    pyautogui.press(
                        "enter"
                    )

                    # WAIT CHAT OPEN
                    time.sleep(2)

                    # TAB TO MESSAGE BOX
                    pyautogui.press(
                        "tab"
                    )

                    time.sleep(1)

                    # PASTE MESSAGE
                    pyperclip.copy(
                        final_message
                    )

                    pyautogui.hotkey(
                        "command",
                        "v"
                    )

                    time.sleep(1)

                    # SEND MESSAGE
                    pyautogui.press(
                        "enter"
                    )

                    speak(
                        "Message sent successfully"
                    )

                except Exception as e:

                    print(e)

                    speak(
                        "Unable to send message"
                    )

            # WHATSAPP CALL
            elif "call" in command:

                try:

                    speak(
                        "Kisko call karna hai"
                    )

                    with sr.Microphone() as source:

                        recognizer.adjust_for_ambient_noise(
                            source,
                            duration=1
                        )

                        audio = recognizer.listen(
                            source
                        )

                        contact = recognizer.recognize_google(
                            audio
                        )

                    print("CALL:", contact)

                    speak(
                        f"Calling {contact}"
                    )

                    # OPEN WHATSAPP
                    os.system(
                        "open -a 'WhatsApp'"
                    )

                    time.sleep(4)

                    # SEARCH CONTACT
                    pyautogui.hotkey(
                        "command",
                        "f"
                    )

                    time.sleep(1)

                    pyperclip.copy(
                        contact
                    )

                    pyautogui.hotkey(
                        "command",
                        "v"
                    )

                    time.sleep(2)

                    pyautogui.press(
                        "enter"
                    )

                    # WAIT CHAT OPEN
                    time.sleep(3)

                    # TAB TO CALL BUTTON
                    pyautogui.press("tab")
                    pyautogui.press("tab")
                    pyautogui.press("tab")

                    time.sleep(1)

                    # START CALL
                    pyautogui.press(
                        "enter"
                    )

                    speak(
                        "Call started"
                    )

                except Exception as e:

                    print(e)

                    speak(
                        "Unable to start call"
                    )

            # NORMAL AI CHAT
            else:

                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {
                            "role": "system",
                            "content": """
You are Hey Dude AI.

Rules:
- Reply in same language as user
- Be friendly
- Speak short responses
- Sound futuristic
- If user speaks Hinglish reply in Hinglish
- If Hindi then Hindi
- If English then English
"""
                        },
                        {
                            "role": "user",
                            "content": text
                        }
                    ]
                )

                ai_response = completion.choices[0].message.content

                speak(
                    ai_response
                )

    except Exception as e:

        print("ERROR:", e)
