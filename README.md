# Customer Support Bot with Memory 🤖

## Overview

This project implements a **Customer Support Chatbot** using **Azure OpenAI** with **external memory**.

The bot remembers previous user issues and provides **context-aware responses** while ensuring conversations of different users are **not mixed**.

It demonstrates how memory can be **created, filtered, and reused** instead of simply accumulating all past conversations.

---

## Features

* User-specific conversation memory
* Context-aware responses using past interactions
* External memory storage using JSON
* Prevents mixing conversations between users
* Stores only recent relevant interactions (last 5)
* Azure OpenAI integration (gpt-4o-mini)
* Simple CLI chatbot
* Optional Streamlit frontend UI
* Clean modular architecture

---

## Project Structure

```
cs_bot1/

src/
 ├── main.py          # CLI chatbot loop
 ├── frontend.py      # Streamlit UI (optional)
 ├── llm.py           # Azure OpenAI integration
 ├── memory.py        # memory storage & retrieval
 ├── prompts.py       # prompt template

data/
 └── memory.json      # stores conversation history

.env                  # API credentials (ignored in git)
requirements.txt
.gitignore
README.md
```

---

## Installation

### 1. Clone the repository

```
git clone <your-repo-link>
cd cs_bot1
```

---

### 2. Create virtual environment

Mac/Linux:

```
python -m venv .venv
source .venv/bin/activate
```

Windows:

```
python -m venv .venv
.venv\Scripts\activate
```

---

### 3. Install dependencies

```
pip install -r requirements.txt
```

---

### 4. Create .env file in project root

Create a file named `.env` and add:

```
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4o-mini
```

---

## Running the Application

### Run CLI chatbot

```
python src/main.py
```

Example:

```
Enter user id: 1

User: My laptop is not working
Bot: Can you describe the issue?

User: It is not turning on
Bot: Please check the power cable connection.
```

---

### Run frontend UI (Streamlit)

```
streamlit run src/frontend.py
```

Opens browser interface for chatting with the bot.

---

## Example Memory (data/memory.json)

```
{
  "1": [
    {
      "question": "My laptop is not working",
      "answer": "Can you describe the issue?"
    },
    {
      "question": "It is not turning on",
      "answer": "Please check the power cable connection."
    }
  ]
}
```

Each user has separate conversation memory.

---

## Key Concept

### Memory must be created, not accumulated

The system:

* stores only important interactions
* limits stored memory to recent conversations
* avoids storing unnecessary messages like greetings or thanks
* retrieves only relevant context for generating responses

This improves response quality and reduces token usage.

---

## Technologies Used

* Python
* Azure OpenAI
* JSON (for memory storage)
* Streamlit (optional frontend)
* python-dotenv

---

## requirements.txt

```
openai
python-dotenv
streamlit
```

---

## How it Works

1. User enters user ID
2. System retrieves past conversation for that user
3. Prompt is built using previous context
4. Azure OpenAI generates response
5. Conversation is stored in memory.json
6. Only last 5 important interactions are kept

---

## Future Improvements

* Vector database memory
* Multi-agent customer support system
* Issue status tracking (open/resolved)
* Database integration
* Authentication system
* Web deployment

---



Customer Support Bot with Memory project for demonstrating context-aware AI systems.
