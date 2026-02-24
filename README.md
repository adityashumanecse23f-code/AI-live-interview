# 🤖 AI Live Interviewer  
An intelligent voice-controlled interview system using **Python**, **Speech Recognition**, **OpenCV**, and **Google Gemini API**.  
This project simulates a real interview experience — asking questions, listening to answers, providing AI-generated evaluation, and displaying a live video feed with “Interview in Progress”.

---

## 🚀 Features

### 🎤 Voice Interaction
- Listens to user commands using `SpeechRecognition`
- Speaks responses using `pyttsx3`
- Fully hands-free experience

### 📹 Live Video Feed
- Opens webcam using OpenCV  
- Displays “Interview in Progress” text overlay  
- Runs in a separate thread for smooth performance  

### 🧠 AI-Powered Evaluation (Gemini API)
- Asks technical + behavioral interview questions  
- Evaluates answers using Google Gemini  
- Provides ratings, feedback, and improvement points  

### 🌐 Smart Voice Commands
Supports commands such as:
- Open websites (YouTube, Google, etc.)
- Open applications (Chrome, Word, Spotify)
- Tell time/date  
- Open files  
- Run programs  
- AI chat using Gemini

### 🎧 Interactive Interview Mode
- Mix of technical and behavioral questions  
- Records your answers  
- Gives AI-based evaluation  
- Final interview performance summary  

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Python** | Core programming |
| **SpeechRecognition** | Voice-to-text |
| **pyttsx3** | Text-to-speech |
| **Google Gemini API** | Intelligent analysis & evaluation |
| **OpenCV** | Webcam/live video feed |
| **Threading** | Parallel video + audio |
| **webbrowser / os / subprocess** | Application automation |

---

## 📂 Project Structure
📁 AI-Live-Interviewer
│── main.py
│── requirements.txt
│── README.md


---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/adityashumanecse23f-code/AI-live-Interviwer.git
cd AI-live-Interviwer

2️⃣ Install Dependencies
pip install -r requirements.txt

3️⃣ Add Your Gemini API Key

Inside the code:

genai.configure(api_key="YOUR_API_KEY")

▶️ How to Run

Run the script:

python main.py


Say commands like:

"Start interview"

"Open YouTube"

"What time is it?"

"Open file report.pdf"

"Tell me about Python"

"Exit"

🎯 Interview Flow

System greets you

Opens webcam

Asks interview questions

Records answers

Sends them to Gemini

Provides evaluation + score

Gives final feedback summary

🧩 Key Code Sections
🎤 Speech Input
query = r.recognize_google(audio)

🗣️ Voice Output
engine.say(text)
engine.runAndWait()

🤖 Gemini AI Evaluation
feedback = ask_gemini(evaluation_prompt)

📷 Webcam Thread
video_thread = threading.Thread(target=start_video_capture)
video_thread.start()

📌 Future Enhancements

Add HR/Manager interview modes

Save interview results as PDF

Add facial expression analysis using CV2

Coding interview mode with live compiler

Dashboard analytics

👨‍💻 Author

Aditya Humane
Computer Science & Engineering

GitHub: adityashumanecse23f-code

⭐ Support

If you like this project, please star ⭐ the repository and follow for more updates!


---

If you want, I can also generate:
✅ `requirements.txt`  
✅ A project logo/banner  
✅ A GIF demo section  
Just tell me!

