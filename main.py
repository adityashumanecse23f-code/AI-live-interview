import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import subprocess
import google.generativeai as genai
import re
import pyaudio
import cv2
import threading
import time

engine = pyttsx3.init()
engine.setProperty('rate', 150)

genai.configure(api_key="AIzaSyASIo8As3oEdSzurpK1EYnNOc0nlKrGCeY")  # Replace with your new Gemini API key

def speak(text):
    print("Jarvis:", text)
    engine.say(text)

    engine.runAndWait()

def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
    try:
        query = r.recognize_google(audio)
        print(f"You said: {query}")
        return query.lower()
    except sr.UnknownValueError:
        speak("Sorry, I did not understand.")
        return ""
    except sr.RequestError:
        speak("Sorry, my speech service is down.")
        return ""

def open_file(filename):
    try:
        os.startfile(filename)
        speak(f"Opening {filename}")
    except Exception as e:
        speak(f"Could not open {filename}. {e}")

def run_program(program):
    try:
        subprocess.Popen(program)
        speak(f"Running {program}")
    except Exception as e:
        speak(f"Could not run {program}. {e}")


def ask_gemini(prompt, stream=True):
    """
    Query Gemini and return the full text response.
    If stream=True, speak partial sentences as they arrive and still return full text.
    """
    try:
        # pick a model from the available list (fallback to a sensible name)
        try:
            models = list(genai.list_models())
            model_name = models[0].name if models else "gemini-pro"
        except Exception:
            model_name = "gemini-pro"

        model = genai.GenerativeModel(model_name)

        if stream:
            response = model.generate_content(prompt, stream=True)
            full_text = ""
            partial = ""
            for chunk in response:
                # SDK chunk may expose .text or .candidates
                text = getattr(chunk, "text", None)
                if not text:
                    cand = getattr(chunk, "candidates", None)
                    if cand and len(cand) > 0:
                        text = getattr(cand[0], "content", None)
                if not text:
                    continue

                full_text += text
                partial += text

                # speak complete sentences as they arrive
                sentences = re.split(r'(?<=[.!?]) +', partial)
                for s in sentences[:-1]:
                    if s.strip():
                        speak(s.strip())
                partial = sentences[-1]

            if partial.strip():
                speak(partial.strip())

            return full_text

        else:
            resp = model.generate_content(prompt)
            text = getattr(resp, "text", None)
            if not text:
                cand = getattr(resp, "candidates", None)
                if cand and len(cand) > 0:
                    text = getattr(cand[0], "content", None)
            return text or ""

    except Exception as e:
        print("Gemini error:", e)
        return ""

speak("Hello, I am Jarvis. How can I help you?")

for m in genai.list_models():
    print(m.name)

def open_website(url):
    # Add 'https://' if not present
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    try:
        webbrowser.open(url)
        speak(f"Opening {url}")
    except Exception as e:
        speak(f"Could not open {url}. {e}")

def open_application(app_name):
    app_paths = {
        "spotify": r"C:\Users\{username}\AppData\Roaming\Spotify\Spotify.exe",
        "chrome": r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "word": r"C:\Program Files\Microsoft Office\root\Office16\WINWORD.EXE",
        "excel": r"C:\Program Files\Microsoft Office\root\Office16\EXCEL.EXE"
    }
    
    try:
        if app_name.lower() in app_paths:
            path = app_paths[app_name.lower()]
            # Replace {username} with actual username if needed
            path = path.replace("{username}", os.getenv("USERNAME"))
            subprocess.Popen(path)
            speak(f"Opening {app_name}")
        else:
            speak(f"Sorry, I don't have the path for {app_name}")
    except Exception as e:
        speak(f"Error opening {app_name}: {e}")

WEBSITES = {
    "youtube": "youtube.com",
    "google": "google.com",
    "facebook": "facebook.com",
    "instagram": "instagram.com",
    "twitter": "twitter.com",
    "linkedin": "linkedin.com",
    "github": "github.com",
    "netflix": "netflix.com",
    "amazon": "amazon.com",
    "spotify": "spotify.com"
}

INTERVIEW_QUESTIONS = {
    "technical": [
        "What programming languages are you familiar with?",
        "Can you explain object-oriented programming concepts?",
        "What is your experience with databases?",
        "How do you handle error handling in your code?",
        "Explain the difference between lists and tuples in Python"
    ],
    "behavioral": [
        "Tell me about yourself",
        "Why should we hire you?",
        "What are your greatest strengths?",
        "Where do you see yourself in 5 years?",
        "Describe a challenging project you worked on"
    ]
}

def start_video_capture():
    cap = cv2.VideoCapture(0)
    while True:
        ret, frame = cap.read()
        if not ret:
            break
            
        # Add "Interview in Progress" text
        cv2.putText(frame, "Interview in Progress", (20, 50),
                   cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
        
        # Show the video feed
        cv2.imshow('Interview Session', frame)
        
        # Press 'q' to quit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    cap.release()
    cv2.destroyAllWindows()

def conduct_interview():
    speak("Welcome to the interview. I'll be your interviewer today.")
    speak("Starting video capture for the interview session.")
    
    # Start video capture in a separate thread
    video_thread = threading.Thread(target=start_video_capture)
    video_thread.daemon = True
    video_thread.start()
    
    speak("We'll go through both technical and behavioral questions.")
    score = 0
    answers = []

    # Mix questions from both categories
    interview_questions = INTERVIEW_QUESTIONS["technical"][:3] + INTERVIEW_QUESTIONS["behavioral"][:3]
    
    for i, question in enumerate(interview_questions, 1):
        speak(f"\nQuestion {i}: {question}")
        answer = listen()
        if not answer:
            continue
            
        answers.append({"question": question, "answer": answer})
        
        evaluation_prompt = f"""
        Evaluate this interview answer:
        Question: {question}
        Answer: {answer}
        
        Rate it from 1-10 and provide brief feedback.
        """
        
        feedback = ask_gemini(evaluation_prompt, stream=False)  # get full feedback text
        if feedback:
            # speak the feedback returned by Gemini
            speak("Evaluation feedback:")
            speak(feedback)
        else:
            speak("I could not get evaluation from the AI right now.")
        score += 1
        
    speak("\nThank you for completing the interview.")
    speak("I'll now provide overall feedback on your performance.")
    
    final_feedback = ask_gemini(f"Provide concise interview feedback for these answers: {answers}", stream=False)
    if final_feedback:
        speak(final_feedback)
    else:
        speak("No overall feedback available.")
    
    # Close video window
    cv2.destroyAllWindows()

while True:
    command = listen()
    if not command:
        continue

    if "start interview" in command or "lets start interview" in command:
        conduct_interview()
    elif "open" in command:
        # Remove "open" and clean the command
        site = command.replace("open", "").strip().lower()
        
        # Check if it's a known website
        if site in WEBSITES:
            open_website(WEBSITES[site])
        # Check if it's a direct URL
        elif ".com" in site or ".org" in site or ".net" in site:
            open_website(site)
        # Check if it's an application
        else:
            open_application(site)
    elif "what time" in command:
        now = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
    elif "what date" in command:
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        speak(f"Today's date is {today}")
    elif "open file" in command:
        filename = command.replace("open file", "").strip()
        open_file(filename)
    elif "run" in command:
        program = command.replace("run", "").strip()
        run_program(program)
    elif "exit" in command or "quit" in command:
        speak("Goodbye!")
        break
    elif "open" in command:
        app = command.replace("open", "").strip()
        if app:
            open_application(app)
    else:
        answer = ask_gemini(command)
        speak(answer)