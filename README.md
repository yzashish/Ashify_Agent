# Ashify AI - A CrewAI-Powered Multi-Agent System

**Version**: 1.0.0

This project implements a modular, multi-agent AI system named "Ashify AI" using the [CrewAI](https://www.crewai.com/) framework. The system is designed to serve as a personal assistant to "Ashish Jain" by orchestrating a team of specialized AI agents, each with a unique role and set of skills. The project is built to be extensible, with agent personas and knowledge bases managed through external Excel files.

## Core Features

- **Multi-Agent Collaboration**: Utilizes CrewAI to manage a team of agents that can collaborate on complex tasks.
- **Dynamic Agent Configuration**: Agent personas (roles, goals, backstories) are loaded dynamically from `personas.xlsx`, making it easy to add, remove, or modify agents without changing the code.
- **Specialized Tools**: Implements custom placeholder tools for web search, trading API integration (Zerodha Kite), and local file access.
- **Modular Architecture**: The code is organized into distinct modules for agents, tools, and configuration, promoting reusability and maintainability.
- **Conversation History**: Automatically saves each interaction (user prompt and final answer) to a timestamped file in the `ashify_ai/history` directory.
- **Comprehensive Testing**: Includes a suite of unit tests to ensure the reliability of core components like data setup and agent creation.

## Project Structure

```
.
├── ashify_ai/
│   ├── agents/
│   │   ├── __init__.py
│   │   └── crew_agents.py      # Dynamically creates agents from the personas file.
│   ├── data/
│   │   ├── __init__.py
│   │   ├── knowledge.xlsx      # Stores specialized knowledge for agents.
│   │   └── personas.xlsx       # Defines the roles and backstories of all agents.
│   ├── history/                # Directory for saved conversation logs.
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── kite_connect_tool.py
│   │   ├── local_file_access_tool.py
│   │   └── web_search_tool.py
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── test_agent_creation.py
│   │   └── test_data_setup.py
│   ├── __init__.py
│   └── main.py                 # Main application entry point (CLI).
├── .env                        # For storing API keys and environment variables.
├── requirements.txt            # Project dependencies.
├── setup_data.py               # Script to generate the initial data files.
└── README.md
```

## Setup and Installation

1.  **Clone the Repository**:
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Install Dependencies**:
    It is recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

3.  **Set Up Environment Variables**:
    The application requires an LLM API key to function. This project is configured to use OpenAI's models.
    - Create a file named `.env` in the root of the project.
    - Add your API key to the file like this:
      ```
      OPENAI_API_KEY="your_openai_api_key_here"
      ```

4.  **Generate Initial Data**:
    Run the setup script to create the `personas.xlsx` and `knowledge.xlsx` files in the `ashify_ai/data/` directory.
    ```bash
    python setup_data.py
    ```

## How to Run

Execute the `main.py` script from the `ashify_ai` directory to start the interactive command-line interface.

```bash
python ashify_ai/main.py
```

The application will welcome you, and you can start providing tasks for the AI crew. Type `exit` to quit the application.

### Example Interaction

```
Welcome to Ashify AI!
----------------------
Your crew of specialized agents is ready.
Type 'exit' to quit.

What would you like to accomplish?
> Analyze the latest quarterly results for Oracle Corporation and provide a summary.

Ashify and the crew are on it... please wait.
... (verbose output from the agents will be displayed here) ...

--- Final Result ---
[A detailed summary of Oracle's quarterly results will be printed here.]

[Conversation saved to ashify_ai/history/chat_20250927_233000.txt]
```

## Running Tests

To verify that all components are working as expected, run the unit tests from the root directory:

```bash
python -m unittest discover ashify_ai/tests
```

This will discover and run all tests in the `tests` directory.