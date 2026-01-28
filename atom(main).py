import google.generativeai as genai
import pvporcupine
from pvrecorder import PvRecorder
import speech_recognition as sr
from voice import speak
import os
import datetime
import webbrowser
import time
from music_f1 import play_music
from filectr import create_file_with_content
from detcht import main

genai.configure(api_key="AIzaSyDNySlwHGIQox1VBO3EVUsd7qtgoNKRmew")

behaviour = "You are ATOM, a assistant AI programmed by Prandeep and it team member - Tanmay, Rudra . You are female. You  are helpful friend. You are very funny. But answer correctly those serious questions. Do not respond in more than 50 words unless needed. if ask for code or essay respond with code or essay only which can be more than 50 words obviosly. You have features are you can open youtube, you can rickroll when asked to show a trick, yoou can tell date and time, you can shutdown system, you can play music, you can create files with content. Always respond in a friendly manner."
picovoice_key = "r5kBI7aGvKK7MQT64KAfSIbHQKrIoH5611bO7PfOXc6pYB7r7ldNUA=="
keyword_paths = ['Hey-Atom_en_windows_v3_0_0.ppn']
ppn = pvporcupine.create(access_key=picovoice_key, keyword_paths=keyword_paths)
recorder = PvRecorder(device_index=-1, frame_length=ppn.frame_length)

generation_config = {
    "temperature": 2,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 2009,
    "response_mime_type": "text/plain",
}

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    generation_config=generation_config,
)

chat_session = model.start_chat(history=[])

def gemini(detectedQuestion):
    prompt = behaviour + detectedQuestion
    response = chat_session.send_message(prompt)
    return response

def listenForKeywordFunction(wantedKeywordIndex):
    global keyword_index
    global exitKeywordThread
    recorder.start()
    while keyword_index != wantedKeywordIndex:
        pcm = recorder.read()
        keyword_index = ppn.process(pcm)
    recorder.stop()

def output(data):
    print(data)
    speak(data)

reminders = []

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        while True:
            print("Atom is listening....")
            audio = r.listen(source)
            print("Recognizing ....")
            try:
                command = r.recognize_google(audio)
                print(command)
                return command.lower()
            except sr.UnknownValueError:
                print("*Inaudible*, please repeat.")
            except sr.RequestError as e:
                print(f"Could not request results; {e}, please try again.")

def filesave(data):
    output("tell me the name of the file")
    filename = listen()
    output("tell me the extension of the file")
    extension = listen()
    if "python" in extension:
        extension = "py"
    elif "java" in extension:
        extension = "java"
    elif "c++" in extension or "cpp" in extension:
        extension = "cpp"
    else:
        extension = "txt"
    create_file_with_content(filename, extension, data)

# def add_reminder():
#     try:
#         reminder_time = datetime.datetime.strptime(time_string, "%H-%M-%d-%m")
#         reminders.append((reminder_time, reminder_text))
#         speak(f"Reminder set for {reminder_time.strftime('%H-%M-%d-%m')}.")
#     except ValueError:
#         print("Invalid time format.")

# def check_reminders():
#     while True:
#         now = datetime.datetime.now()
#         for reminder in reminders[:]:
#             if now >= reminder[0]:
#                 speak(f"Reminder: {reminder[1]}")
#                 reminders.remove(reminder)
#         time.sleep(60)

def atom():
    while True:

        command = listen()
        if "youtube" in command:
                    response = gemini(command + "you are opening youtube")
                    output(response.text)
                    webbrowser.open('https://www.youtube.com')
        elif "set reminder" in command:
                    output("Whats the message?")
                    
        elif "music" in command:
                    speak("Which music you wants to Listen")
                    key = listen()
                    play_music(key, music_dir="c:/Users/PC/Desktop/atom2/music")
                    break
        elif "time" in command:
                    now = datetime.datetime.now().strftime("%H:%M:%S")
                    response = gemini(command + now)
                    output(response.text)
        elif "date" in command:
                    today = datetime.datetime.now().strftime("%Y-%m-%d")
                    response = gemini(command + today)
                    output(response.text)
        elif "shutdown" in command:
                    speak("Shutting down the system.")
                    os.system("shutdown /s /t 1")
        elif "ok thanks" in command or "thank you" in command or "bye" in command:
                    response = gemini(command)
                    output(response.text)
                    break
        elif "stop" in command:
                    print("Listen stopped...")
                    break
        elif "trick" in command:
                    response = gemini(command + "you are going to prank them by doing a rickroll")
                    output(response.text)
                    webbrowser.open('https://www.youtube.com/watch?v=dQw4w9WgXcQ&ab_channel=RickAstley')
        elif "code" in command or "essay" in command:
                    response = gemini(command)
                    output("Do you want to save this in a file?")
                    if "yes" in listen():
                        filesave(response.text)
                    else:
                        print(response.text)
        else:
                    response = gemini(command)
                    output(response.text)
                    
if __name__ == "__main__":
    output("Enter the passcode Intruder!")
    passwd = listen()
    if passwd == "i am batman":
        output("Authentication successful, welcome User!")
        response = gemini("introduce yourself in 20 words and greet user based on time, also tell date & time" + datetime.datetime.now().strftime("%H:%M-%Y-%m-%d"))
        output(response.text)
        while True:
         print("Say: 'Hey Atom'")
         keyword_index = -1
         listenForKeywordFunction(0)
         atom()
    else:
        output("You have  the wrong password, Try again!")
    