# TeamZamp Agent - AI Coding Assistant

A production-ready AI coding assistant with command execution capabilities, voice input support, and professional UI.

## 🌟 Features

- ✅ **Command Execution**: Execute system commands and capture output
- ✅ **File Operations**: Create, read, and manage files programmatically  
- ✅ **Voice Input**: Optional voice-to-text input using speech recognition
- ✅ **Streaming Responses**: Real-time streaming of AI responses
- ✅ **Professional UI**: Colored console output with clear formatting
- ✅ **Conversation Memory**: MongoDB-based conversation history
- ✅ **Comprehensive Logging**: File and console logging with multiple levels
- ✅ **Error Handling**: Robust error handling throughout the application
- ✅ **Configurable**: Environment-based configuration system

## 📋 Prerequisites

- Python 3.11+
- MongoDB (local or remote)
- OpenAI API key
- Microphone (optional, for voice input)

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/Ravi02RR/coding-assistant.git
cd cursor-clone
```

### 2. Install Dependencies

Using UV (recommended):
```bash
uv sync
```

Or using pip:
```bash
pip install -r requirements.txt
```

### 3. Set Up Environment Variables

Copy the example environment file:
```bash
cp .env.example .env
```

Edit `.env` and add your configuration:
```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o
MONGODB_URI=mongodb://root:example@localhost:27017/
```

### 4. Start MongoDB

Using Docker Compose (recommended):
```bash
docker-compose up -d
```

Or use your own MongoDB instance.

### 5. Run the Agent

```bash
python main.py
```

## 🎯 Usage

### Text Input Mode

By default, the agent accepts text input:

```
👤 You: List all files in the current directory
```

### Voice Input Mode

Enable voice input in `.env`:
```env
ENABLE_AUDIO=true
```

The agent will prompt you to speak when ready.

### Available Commands

The agent can help you with:

- **File Operations**: "Create a Python script", "Read the config file"
- **System Commands**: "List files", "Check Python version", "Show directory structure"
- **Code Generation**: "Write a function to sort arrays", "Create a REST API"
- **Debugging**: "Check for syntax errors", "Explain this code"

### Exit the Agent

Type any of these commands:
- `exit`
- `quit`
- `bye`
- `goodbye`

Or press `Ctrl+C` twice.

## 📁 Project Structure

```
cursor-clone/
├── main.py                 # Main entry point
├── src/
│   ├── config.py          # Configuration management
│   ├── prompts.py         # System prompts
│   ├── graph.py           # LangGraph agent definition
│   ├── getAudio.py        # Voice input handling
│   ├── texttospeach.py    # Text-to-speech (optional)
│   ├── tools/
│   │   └── tools.py       # Tool definitions (commands, file ops)
│   └── utils/
│       ├── logger.py      # Logging utilities
│       ├── console.py     # Console UI utilities
│       └── __init__.py
├── output/                 # Generated files directory
├── logs/                   # Application logs
├── .env                    # Environment variables (create from .env.example)
├── .env.example           # Example environment variables
├── pyproject.toml         # Project dependencies
└── docker-compose.yml     # MongoDB setup
```

## ⚙️ Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_API_KEY` | - | Your OpenAI API key (required) |
| `OPENAI_MODEL` | `gpt-4o` | OpenAI model to use |
| `MONGODB_URI` | `mongodb://root:example@localhost:27017/` | MongoDB connection string |
| `MONGODB_DATABASE` | `langgraph_db` | MongoDB database name |
| `THREAD_ID` | `default` | Conversation thread identifier |
| `MAX_ITERATIONS` | `10` | Maximum conversation iterations |
| `COMMAND_TIMEOUT` | `30` | Command execution timeout (seconds) |
| `ENABLE_AUDIO` | `true` | Enable voice input |
| `PAUSE_THRESHOLD` | `4` | Speech recognition pause threshold |
| `LOG_LEVEL` | `INFO` | Logging level (DEBUG, INFO, WARNING, ERROR) |
| `ENABLE_FILE_LOGGING` | `true` | Enable logging to files |

## 🛠️ Tools Available

### 1. exec_os_command
Execute system commands and capture output.

**Examples:**
- `dir` or `ls` - List files
- `python --version` - Check Python version
- `git status` - Check git status

### 2. create_file
Create or overwrite files with content.

**Examples:**
- Create Python scripts
- Generate configuration files
- Save code snippets

### 3. read_file_content
Read and display file contents.

**Examples:**
- Read configuration files
- Analyze code files
- Check file contents

## 🎨 Features in Detail

### Professional Console UI

- **Colored Output**: Different colors for user, assistant, tools, errors
- **Structured Display**: Clear sections for understanding, action, and results
- **Real-time Streaming**: See responses as they're generated
- **Progress Indicators**: Visual feedback for operations

### Robust Error Handling

- Graceful handling of API errors
- Command execution timeouts
- Permission and file not found errors
- Network and connection issues
- Automatic fallback mechanisms

### Comprehensive Logging

- Console logging with timestamps
- File-based logging with rotation
- Multiple log levels (DEBUG, INFO, WARNING, ERROR)
- Structured log format

### Conversation Memory

- MongoDB-based persistence
- Thread-based conversation history
- Context-aware responses
- Resume previous conversations

## 🔒 Security Features

- Command timeout protection (30s default)
- Safe command execution with subprocess
- No direct shell injection
- User confirmation for destructive operations
- Configurable file output directory

## 🐛 Troubleshooting

### MongoDB Connection Issues

Ensure MongoDB is running:
```bash
docker-compose ps
```

Restart if needed:
```bash
docker-compose restart
```

### Audio Input Not Working

Install PyAudio dependencies:

**Windows:**
```bash
pip install pipwin
pipwin install pyaudio
```

**Linux:**
```bash
sudo apt-get install portaudio19-dev
pip install pyaudio
```

**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

### OpenAI API Errors

- Verify your API key is correct in `.env`
- Check your OpenAI account has credits
- Ensure you have access to the specified model

## 📊 Logging

Logs are stored in the `logs/` directory with daily rotation:

```
logs/
├── agent_20241205.log
├── agent_20241204.log
└── ...
```

View logs in real-time:
```bash
tail -f logs/agent_$(date +%Y%m%d).log
```

## 🤝 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📝 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/) and [LangGraph](https://langchain-ai.github.io/langgraph/)
- Powered by [OpenAI](https://openai.com/)
- Database: [MongoDB](https://www.mongodb.com/)

## 📧 Support

For issues and questions:
- GitHub Issues: [Report a bug](https://github.com/Ravi02RR/coding-assistant/issues)
- Documentation: [Wiki](https://github.com/Ravi02RR/coding-assistant/wiki)

---

Made with ❤️ by TeamZamp
