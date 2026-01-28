![JARVIS AI Banner](https://images.unsplash.com/photo-1550751827-4bd374c3f58b?q=80&w=2070&auto=format&fit=crop&ixlib=rb-4.0.3)

# J.A.R.V.I.S. (Intelligent System) 🤖

**A voice-activated AI Assistant powered by Google's Gemini 2.0 Flash.** JARVIS allows you to control your PC, browse the web, and draft notes using only your voice.

## 🚀 Features
* **🗣️ Voice Activation:** Uses `SpeechRecognition` to understand natural language commands.
* **🧠 Advanced Intelligence:** Powered by Google's **Gemini Pro/Flash API** for human-like conversation.
* **💻 System Control:** Adjust volume, take screenshots, and minimize windows.
* **🌐 Web Automation:** Search YouTube and Google directly via voice command.
* **📝 Dictation Mode:** Opens Notepad and types out your thoughts automatically.

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/JoseValdivia/JARVIS_AI.git](https://github.com/JoseValdivia/JARVIS_AI.git)
    cd JARVIS_AI
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Setup your API Key:**
    * Create a file named `.env` in the project folder.
    * Add your Google Gemini API key inside:
        ```env
        GENAI_API_KEY=your_actual_api_key_here
        ```

## 🎮 Usage

Run the main script:
```bash
python Jarvis.py
🗣️ Example Commands
"Open YouTube and search for Python tutorials"

"Open Notepad and write remind me to buy milk"

"What time is it?"

"Take a screenshot"

"Volume up"

🛡️ Security Note
This project uses a .env file to store sensitive API keys. The key is not included in this repository for security reasons.

Built by Jose Valdivia