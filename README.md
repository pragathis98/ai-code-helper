# AI Code Helper

>[!CAUTION]
>DISCLAIMER: This is a learning application designed for educational purposes. It allows an AI model to execute code directly on your local machine. It is NOT recommended to run this on your primary machine or in a production environment. Running AI-generated code locally can lead to accidental data loss, system instability, or security vulnerabilities.

An agentic AI assistant built with the Google Gemini SDK that can interact with your local file system. It uses dynamic function calling to bridge the gap between LLM reasoning and local code execution.
🚀 Features

    Autonomous Agent Loop: Uses a recursive loop to handle multi-step tasks (e.g., "Read the file, fix the bug, and verify by running it").

    Dynamic Function Calling: Gemini autonomously decides when to list, read, write, or execute Python files.

    Verbose Debugging: Real-time tracking of prompt/response tokens and raw tool outputs using the --verbose flag.

    Modular Architecture: Clean separation between the AI orchestration logic and the tool implementations.

# 🛠 Project Structure
```
├── functions/              # Gemini Tool Definitions
│   ├── call_functions.py   # Router for mapping/executing tool calls
│   ├── get_file_content.py # Reads local file contents
│   ├── get_files_info.py   # Lists files and metadata
│   ├── run_python_file.py  # Executes Python scripts locally (USE WITH CAUTION)
│   └── write_file.py       # Writes AI-generated code to disk
├── main.py                 # Core Agent Loop & Gemini Client
├── config.py               # System prompts and configuration
├── .env                    # Environment variables (API Keys)
└── pyproject.toml          # Dependency management
```

# 📥 Setup

    Clone & Navigate:
    Bash

    git clone <repo-url>
    cd aicode

    Environment Configuration:
    Create a .env file in the root directory:
    Code snippet

    GEMINI_API_KEY=your_api_key_here

    Install Dependencies:
    Bash

    pip install .

# 🕹 Usage

Run the helper by passing a natural language prompt.

Basic Prompt:
Bash

python main.py "List the files in this directory."

Complex Multi-step Prompt (Verbose):
Bash

python main.py "Create a file called math_test.py that calculates the area of a circle, then run it." --verbose

## 🧠 How it Works

    Reasoning: The AI receives your prompt and decides if it needs a tool (e.g., get_files_info).

    Execution: main.py intercepts the function_call, executes the local Python function, and captures the output.

    Feedback: The result is fed back to the AI as a tool role message.

    Loop: This continues (up to 20 iterations) until the AI provides a final natural language answer.

## ⚠️ Safety & Notes

    Local Execution: This tool executes code on your local machine. Be cautious when asking the AI to delete files or run complex scripts.

    Iteration Limit: The agent is capped at 20 turns to prevent infinite loops in case of tool failures.

    Testing: Unit tests for individual tools are provided (e.g., test_write_file.py) to ensure file operations are stable before running the agent.