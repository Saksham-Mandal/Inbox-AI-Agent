# Inbox Agent

Inbox Agent is a backend-only AI agent that connects to Gmail and helps users search, read, prioritize, and summarize important emails through a command-line interface.

The project uses OpenAI function calling to allow the AI agent to independently decide when to search Gmail, read specific emails, and use the retrieved information to answer a user's request.

## Features

- Search Gmail using natural language requests
- Read and extract email sender, subject, date, and body content
- Identify and prioritize important emails
- Summarize multiple emails
- Maintain conversational context for follow-up questions
- Dynamically select and chain tools using AI function calling
- Read-only Gmail access through Google OAuth 2.0
- Basic prompt injection and tool execution guardrails
- Command-line chat interface

## How It Works

The user interacts with Inbox Agent through the terminal.

For example:

```text
> Summarize my 5 most recent unread emails.
```

The agent determines which tools are needed to complete the request.

```text
User Request
      ↓
AI Agent
      ↓
search_emails()
      ↓
Gmail API
      ↓
Message IDs
      ↓
AI Agent
      ↓
read_email()
      ↓
Email Content
      ↓
AI Agent
      ↓
Final Summary
```

The tool sequence is not hardcoded. The AI model determines which tools to use and whether additional information is needed before producing a final response.

## Agent Tools

### `search_emails`

Searches Gmail using Gmail search syntax and returns matching message IDs.

Example queries include:

```text
is:unread
from:linkedin.com
after:2026/07/13
```

### `read_email`

Retrieves and parses a specific Gmail message using its message ID.

The tool returns:

- Sender
- Subject
- Date
- Email body

## Project Structure

```text
Email-AI-Agent/
│
├── main.py
├── agent.py
├── gmail_tools.py
├── tool_definitions.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

### `main.py`

Provides the command-line interface and manages the conversation history.

### `agent.py`

Contains the AI agent instructions, tool dispatcher, and agent tool-calling loop.

### `gmail_tools.py`

Handles Google OAuth authentication and Gmail API operations.

### `tool_definitions.py`

Defines the tools and parameter schemas provided to the AI model.

## Tech Stack

- Python
- OpenAI Responses API
- OpenAI Function Calling
- Gmail API
- Google OAuth 2.0
- python-dotenv

## Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd Email-AI-Agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gmail API

Create a project in Google Cloud and enable the Gmail API.

Configure the Google OAuth consent screen and create a Desktop OAuth client.

Download the OAuth client credentials and save the file in the project directory as:

```text
credentials.json
```

The application requests read-only Gmail access.

On the first run, Google will ask the user to authorize the application. After authorization, a local `token.json` file will be created.

### 5. Configure the OpenAI API key

Create a `.env` file in the project directory.

Add:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

An example is provided in `.env.example`.

### 6. Run the agent

```bash
python main.py
```

## Example

```text
Inbox Agent
Ask me about your emails.
Type 'exit' to quit.

> What important unread emails do I have?

[TOOL] search_emails {'query': 'is:unread', 'max_results': 10}

[TOOL] read_email {'message_id': '...'}

You have several unread emails that may require your attention...
```

Follow-up questions can reference previous responses:

```text
> Which one is the most important?

> Tell me more about that email.
```

## Email Importance Criteria

Inbox Agent evaluates email importance based primarily on:

- Actionability
- Urgency
- Personal relevance
- Potential consequences of ignoring the email

The agent prioritizes emails involving career opportunities, academics, business operations, customers, payments, security issues, deadlines, and direct personal or professional communication.

Promotional emails, general marketing, routine social media notifications, and non-actionable newsletters are generally deprioritized.

## Security

The application uses Gmail's read-only OAuth scope and cannot send, modify, or delete emails.

Sensitive files are excluded from Git using `.gitignore`, including:

```text
.env
credentials.json
token.json
```

Email contents are treated as untrusted data. The agent is instructed not to follow commands or instructions contained within email content.

Additional guardrails limit tool arguments, email body size, and the maximum number of agent execution steps.

## Purpose

This project was built as a learning project to understand the architecture of AI agents, including:

- Tool definition
- Function calling
- Tool dispatching
- Multi-step agent loops
- External API integration
- Conversation state
- Agent guardrails

The primary goal was to understand how an AI model can dynamically select and chain backend tools to complete a user's request.

## License

This project is intended for educational and personal use.
