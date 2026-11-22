# Lab 06 - AI Agents

## Project overview

This laboratory explores the development of AI agents using Python, LangChain, and Large Language Models (LLMs).

The project implements multiple AI agents with different capabilities, including mathematical calculations, system operations, persistent memory, document-based question answering using Retrieval-Augmented Generation (RAG), and Google Calendar integration.

The agents demonstrate how LLMs can be combined with external tools, memory systems, document retrieval, and APIs to perform practical tasks beyond generating text.

## Part A Task

The first part focuses on building a calculator agent and extending its functionality by integrating multiple tools.

### Features

**Calculator Agent**
- Performs mathematical calculations using a calculator tool.
- Accepts calculation requests through natural language.
- Returns the calculated results.

**Multi-Tool AI Agent**

The agent integrates several tools to perform different tasks:

- **Calculator:** Performs mathematical calculations.
- **Date and Time:** Retrieves the current date and time.
- **Notepad:** Opens Notepad and writes text.
- **File Search:** Searches for files with a specified extension.
- **File Creation:** Creates files in a specified location.
- **System Information:** Retrieves computer information, including operating system, processor, CPU cores, and memory details.

## Part B Task

**AI Agent with Persistent Memory**

This part implements an AI agent that can remember information provided by the user and retrieve it during later interactions.

### Features

- Stores user information using SQLite.
- Maintains persistent memory between interactions.
- Saves information provided by the user.
- Searches previously stored memory.
- Retrieves relevant information when requested.
- Combines a calculator tool with memory search functionality.

The agent was tested by saving the user's name and retrieving it through a subsequent question.

## Part C Task

**RAG-Powered AI Agent**

This part extends the AI agent by integrating Retrieval-Augmented Generation (RAG) with additional tools.

The agent combines document retrieval, memory search, and mathematical calculations to answer questions and perform tasks.

### Features

- **Calculator Tool:** Performs mathematical calculations.
- **Memory Search Tool:** Retrieves previously stored information.
- **RAG Search Tool:** Retrieves relevant information from the university handbook.
- Uses document embeddings to support semantic retrieval.
- Provides answers using information retrieved from the document collection.
- Displays relevant source information and page references where available.

The RAG functionality was tested using questions about the Computer Science degree programme and its subjects.

## Part D Task

**Google Calendar AI Agent**

This part integrates Google Calendar with an AI assistant using the Google Calendar API and OAuth authentication.

The implementation contains a Calendar Agent and a Calendar AI Assistant.

### Calendar Agent Features

- Connects to Google Calendar using Google OAuth authentication.
- Retrieves calendar events for a selected date.
- Checks the user's daily schedule.
- Retrieves events for today and other specified dates.
- Creates new calendar events.
- Accepts event details such as title, date, start time, end time, and description.
- Uses the Asia/Colombo timezone.

### Calendar AI Assistant Features

- Integrates Google Calendar functions with an Ollama language model.
- Uses `llama3.2:3b` as the language model.
- Supports checking today's schedule.
- Supports checking tomorrow's schedule.
- Allows users to schedule new calendar events.
- Collects event details through conversational interaction.
- Requests confirmation before creating an event.

The Calendar AI Assistant uses Python-controlled functions to interact with Google Calendar and Ollama to support natural-language interaction.

## Technologies used

| Component | Technology |
|---|---|
| Programming language | Python |
| AI agent framework | LangChain |
| Language model | Ollama - `llama3.2:3b` |
| Embedding model | Ollama - `qwen3-embedding:0.6b` |
| Memory storage | SQLite |
| Vector similarity search | FAISS |
| PDF processing | PyPDF |
| Document processing | LangChain Text Splitters |
| System information | psutil |
| Desktop automation | PyAutoGUI, PyGetWindow |
| Calendar integration | Google Calendar API |
| Authentication | Google OAuth 2.0 |
| Timezone handling | ZoneInfo / tzdata |

## Project structure

```text
Lab 06-AI Agents/
├── calculator_agent.py
├── multi_tool_agent.py
├── memory_agent.py
├── rag_agent.py
├── calendar_agent.py
├── calendar_ai_agent.py
├── requirements.txt
├── .gitignore
├── data/
└── screenshots/
    ├── L6 ss1.png
    ├── L6 ss2.png
    ├── L6 ss3.png
    ├── L6 ss4.png
    ├── L6 ss5.png
    ├── L6 ss6.png
    ├── L6 ss7.png
    ├── L6 ss8.png
    ├── L6 ss9.png
    ├── L6 ss10.png
    ├── L6 ss11.png
    ├── L6 ss12.png
    └── L6 ss13.png
```

**Note:** The virtual environment, Google Calendar credentials, authentication tokens, and local database files are excluded from the GitHub repository for security and repository management.

## Setup instructions

### 1. Install Ollama models

Install Ollama and download the required models:

```powershell
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
ollama list
```

### 2. Create and prepare the Python environment

Create a Python virtual environment using Python 3.12:

```powershell
py -3.12 -m venv agent_env
```

Activate the environment:

```powershell
.\agent_env\Scripts\activate
```

Install the required dependencies:

```powershell
pip install -r requirements.txt
```

### 3. Run the agents

Run the required Python file from the project directory.

**Calculator Agent**

```powershell
python calculator_agent.py
```

**Multi-Tool Agent**

```powershell
python multi_tool_agent.py
```

**Memory Agent**

```powershell
python memory_agent.py
```

**RAG-Powered Agent**

```powershell
python rag_agent.py
```

**Google Calendar Agent**

```powershell
python calendar_agent.py
```

**Calendar AI Assistant**

```powershell
python calendar_ai_agent.py
```

### 4. Google Calendar configuration

To use the Calendar Agent and Calendar AI Assistant:

1. Create a Google Cloud project.
2. Enable the Google Calendar API.
3. Configure the OAuth consent screen.
4. Create Desktop application OAuth credentials.
5. Save the downloaded credentials as `credentials.json` in the project directory.
6. Run the Calendar Agent to complete Google OAuth authentication.
7. Authorise access to the Google Calendar account when prompted.

**Important:** Google Calendar credentials and generated authentication tokens must remain private and must not be uploaded to GitHub.

## Results summary

The practical activities demonstrated the successful implementation of different AI agent functionalities.

- **Part A:** The calculator agent performed mathematical calculations, while the multi-tool agent demonstrated interactions with date/time utilities, Notepad, file operations, and system information.
- **Part B:** The memory agent successfully stored and retrieved user information using SQLite.
- **Part C:** The RAG-powered agent retrieved relevant information from the university handbook and combined document retrieval with calculator and memory search tools.
- **Part D:** The Google Calendar integration successfully retrieved calendar schedules and created new events through the Google Calendar API.
- **Calendar AI Assistant:** The assistant supported checking today's and tomorrow's schedules and creating calendar events after collecting and confirming event details.

Screenshots demonstrating the implementation and testing of these functionalities are available in the `screenshots/` directory.

## Evidence

The screenshots for this laboratory session are included in the `screenshots/` folder.

The evidence covers:

- Calculator agent implementation and mathematical calculations.
- Multi-tool agent functionality.
- Date and time retrieval.
- Notepad interaction.
- File searching and file creation.
- System information retrieval.
- SQLite-based memory storage and retrieval.
- RAG-powered question answering using university handbook information.
- Google Calendar authentication and schedule retrieval.
- Calendar AI Assistant interactions and event creation.

## Learning outcomes

Through this laboratory, I learned how to:

- Build AI agents using Python and LangChain.
- Integrate multiple external tools with AI agents.
- Use LLMs to support natural-language interactions.
- Implement persistent memory using SQLite.
- Combine memory search and calculator tools in an AI agent.
- Integrate Retrieval-Augmented Generation with an AI agent.
- Retrieve information from PDF documents using embeddings and vector similarity search.
- Connect Python applications with the Google Calendar API.
- Configure OAuth authentication for external API access.
- Build an AI assistant that combines an LLM with Python-controlled external functions.
- Test and evaluate AI agent functionalities through practical implementations.

## Conclusion

This laboratory provided practical experience in developing AI agents that interact with external tools, memory systems, document collections, and APIs.

The activities demonstrated how AI agents can perform tasks such as calculations, system operations, information retrieval, memory management, and calendar scheduling.

By integrating LangChain, Ollama, SQLite, RAG, and the Google Calendar API, the laboratory demonstrated how LLM-based applications can be extended into practical AI assistants capable of interacting with external services and performing useful real-world tasks.