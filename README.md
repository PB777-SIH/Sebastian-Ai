# Sebastian AI - Personal Desktop Voice Assistant

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Active%20Development-yellow.svg)](#)

Sebastian AI is a comprehensive Python-based desktop voice assistant designed to make your daily digital interactions more efficient and intuitive. With natural voice commands, Sebastian can control your system, manage tasks, provide information, and much more.

## 🎯 Key Features

### 🎙️ Voice Interaction
- **Natural Speech Recognition**: Listens to commands via microphone using SpeechRecognition
- **Text-to-Speech Response**: Responds with clear voice using pyttsx3 engine
- **Wake Word Activation**: Responds to "Sebastian" and variations
- **Respectful Communication**: Addresses users as "my Lady" or "mam"

### 🌐 Internet & Web Actions
- **Website Navigation**: Opens YouTube, Google, Wikipedia, Codex with voice commands
- **Wikipedia Search**: Searches and summarizes Wikipedia articles
- **Live Weather Reports**: Fetches real-time weather for any city
- **Web Automation**: Streamlined access to frequently used sites

### 💻 System Control
- **Application Launcher**: Opens Visual Studio Code, Docker Desktop
- **Media Control**: Plays local music files
- **Time Information**: Provides current time on request
- **File System Access**: Launches applications via shortcuts

### 🧠 AI-Powered Intelligence
- **Gemini AI Integration**: Advanced AI responses for complex queries
- **Local NLP Processing**: Uses RoBERTa-based question-answering for Sebastian-specific queries
- **Contextual Understanding**: Provides both detailed and summarized responses
- **Fallback Intelligence**: Handles unrecognized commands intelligently

### 📝 Personal Memory & Task Management
- **Note Taking**: Remembers important information with "remember that" command
- **Note Recall**: Retrieves saved notes on demand
- **SQLite Task Database**: Persistent task storage and management
- **Task Operations**: Add, list, and complete tasks with voice commands
- **Work Tracking**: Monitor pending and completed tasks

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Microphone for voice input
- Speakers for voice output
- Internet connection for AI features and weather

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/PB777-SIH/Sebastian-Ai.git
   cd Sebastian-Ai
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirement.txt
   ```

3. **Set up API keys**
   - Create a `theKeys.py` file (or update existing one)
   - Add your Gemini AI API key (`orangeKey`)
   - Add your Weather API key (`appleKey`)
   ```python
   orangeKey = "your_gemini_api_key_here"
   appleKey = "your_weather_api_key_here"
   ```

4. **Run Sebastian AI**
   ```bash
   python main.py
   ```

### Required Dependencies
```
speech-recognition
pyttsx3
google-generativeai
wikipedia
requests
transformers
torch
```

## 🎮 Commands & Usage

### Wake Up Sebastian
- "Sebastian"
- "Hey Sebastian"
- "Hello Sebastian"

### Web & Internet
- "Open YouTube" - Opens YouTube
- "Open Google" - Opens Google Search
- "Open Wikipedia" - Opens Wikipedia
- "Open Codex" - Opens Codex learning platform
- "Wikipedia [topic]" - Searches and reads Wikipedia summary
- "Weather in [city]" - Gets current weather report

### System Control
- "Open VS Code" - Launches Visual Studio Code
- "Open Docker" - Launches Docker Desktop
- "Play music" - Plays local music file
- "Time now" - Announces current time

### Memory & Notes
- "Remember that [note]" - Saves a note
- "Recall notes" - Reads all saved notes

### Task Management
- "Add task [task description]" - Adds a new task
- "List tasks" / "Show work" - Lists all pending tasks
- "Complete task [task_id]" - Marks task as completed

### General AI Assistance
- Ask any question for intelligent AI-powered responses
- Sebastian uses Gemini AI for complex queries

### Exit Commands
- "Finish now"
- "Thank you Sebastian"
- "Bye" / "Goodbye"
- "Exit" / "Quit"

## 🏗️ Project Structure

```
sebastian-ai/
├── main.py              # Core application logic and voice command handling
├── db_manager.py        # SQLite database operations for task management
├── theKeys.py          # API keys and context configuration
├── config.py           # Configuration settings
├── assistant_notes.txt # Persistent note storage
├── tasks.db           # SQLite database for task storage
├── requirements.txt   # Python dependencies
└── README.md         # Project documentation
```

## 🔧 Core Technologies

- **Speech Recognition**: Real-time voice-to-text conversion
- **pyttsx3**: Cross-platform text-to-speech synthesis
- **Gemini AI**: Advanced natural language processing
- **Transformers**: Local NLP with RoBERTa model
- **SQLite**: Lightweight database for task persistence
- **Weather API**: Real-time weather data integration
- **Wikipedia API**: Knowledge retrieval and summarization

## 🛠️ Configuration

### Customizing Voice Settings
- Modify speech rate and voice in the `say()` function
- Adjust pause threshold for speech recognition sensitivity

### Adding New Commands
- Extend command recognition in the main loop
- Add new sites to the `sites` array for web navigation
- Implement new functions for additional capabilities

### Database Customization
- Modify `db_manager.py` for enhanced task features
- Add new tables for expanded functionality

## 🔮 Future Improvements

This project is actively being developed. Planned enhancements include:

- [ ] **Enhanced Voice Recognition**: Multiple language support
- [ ] **Smart Home Integration**: IoT device control
- [ ] **Calendar Integration**: Appointment and reminder management
- [ ] **Email Management**: Voice-controlled email operations
- [ ] **Advanced Task Features**: Priority levels, due dates, categories
- [ ] **Music Streaming**: Integration with Spotify/YouTube Music
- [ ] **File Operations**: Voice-controlled file management
- [ ] **System Monitoring**: Performance and resource tracking
- [ ] **Custom Commands**: User-defined voice shortcuts
- [ ] **GUI Interface**: Visual interface for easier interaction

## 🙏 Acknowledgments

- OpenAI for inspiring conversational AI development
- Google for Gemini AI integration
- Hugging Face for transformer models
- The Python community for excellent libraries



**Sebastian AI** - Your intelligent desktop companion, always ready to assist! 🤖✨
