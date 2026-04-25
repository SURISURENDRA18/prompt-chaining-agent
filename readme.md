# Prompt Chaining Agent

A simple LangGraph-based prompt chaining agent that breaks a user query into
smaller tasks, executes each step, and synthesizes the results into a final
answer. It supports both a command-line interface and a Streamlit UI.

## Features

- Plans a query into step-by-step tasks.
- Executes each task through a Groq-hosted LLM.
- Uses DuckDuckGo HTML search for tasks that need current information.
- Combines intermediate outputs into one final response.
- Includes Streamlit and CLI entrypoints.

## Tech Stack

- Python
- LangGraph
- Groq API
- Streamlit
- python-dotenv
- requests

## Project Structure

```text
prompt_chaining_agent/
├── app/
│   ├── core/
│   │   └── llm.py
│   ├── graph/
│   │   ├── builder.py
│   │   └── state.py
│   ├── nodes/
│   │   ├── executor.py
│   │   ├── planner.py
│   │   ├── synthesizer.py
│   │   └── validator.py
│   └── tools.py
├── ui/
│   └── frontend.py
├── run.py
├── requirements.txt
└── readme.md
```

## Setup

Clone the repository:

```bash
git clone https://github.com/SURISURENDRA18/prompt-chaining-agent.git
cd prompt-chaining-agent
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

## Run the App

Start the Streamlit UI:

```bash
streamlit run ui/frontend.py
```

Or run the command-line version:

```bash
python run.py
```

## How It Works

1. The planner node converts the user query into a list of smaller tasks.
2. The executor node runs each task. If the task looks like it needs current
   information, it fetches DuckDuckGo search HTML and passes that context to
   the LLM.
3. The validator node currently passes state through unchanged and can be
   extended for quality checks.
4. The synthesizer node combines all step results into the final answer.

## Notes

- Keep your `.env` file private. It is intentionally ignored by Git.
- The default model is `llama-3.3-70b-versatile` in `app/core/llm.py`.
- Search is intentionally lightweight and returns a trimmed HTML response.
