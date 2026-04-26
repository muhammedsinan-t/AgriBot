# Natural Language Interface for Agriculture Infrastructure (AgriBot)

AgriBot is a command-line chatbot built with standard Python. It provides simple, beginner-friendly answers to common agriculture-related questions, utilizing keyword-based text matching without any external dependencies or machine learning.

## Features
- **Themed User Interface:** Visual CLI enhancements with emoji support, banners, and typing animations.
- **Categorized Knowledge:** Covers crops, weather, irrigation, soil, fertilizers, pest control, farming methods, and harvesting.
- **Robust Keyword Matching:** Maps various synonyms to respective knowledge bases.
- **Suggestive Feedback:** Provides "Did you mean?" suggestions on partial matches.

## Project Structure
```text
AgriBot/
│
├── main.py                # Entry point and chat loop
├── README.md              # Project documentation
│
└── chatbot/               # Chatbot logic module
    ├── __init__.py        
    ├── processor.py       # Input cleaning logic (lowercase, remove punctuation)
    ├── matcher.py         # Keyword matching and suggestion logic
    ├── responses.py       # Knowledge base dictionary
    └── ui.py              # User interface (formatting, banners, and effects)
```

## How to Run

### Command-Line Interface (CLI)
1. Make sure you have Python 3.6+ installed. No external libraries are required.
2. Open a terminal and navigate to the `AgriBot` directory.
3. Run the application:

   ```bash
   python main.py
   ```

### Web Interface (GUI)
1. To run the beautiful Web UI, navigate to the `AgriBot` directory.
2. Run the web server:

   ```bash
   python web_server.py
   ```
3. Open your browser and navigate to `http://localhost:8080`

## Usage Example

```
======================================================
     🌱  Welcome to AgriBot - Your Farming Guide  🚜     
======================================================

🚜 AgriBot: Hello there! I am AgriBot. I can help you with your agriculture-related questions.
--------------------------------------------------

==================================================
🌾 SUPPORTED TOPICS 🌾
==================================================
 🔹 Crops (e.g., 'What crops grow in Kerala?')
 🔹 Weather & Seasons (e.g., 'Impact of drought')
...

👩‍🌾 You: Tell me about drip watering methods.
🚜 AgriBot: Irrigation provides essential water. Types include drip (saves water) and sprinkler (good for large areas). Proper irrigation ensures crop survival.
--------------------------------------------------
```
