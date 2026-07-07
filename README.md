# AI Chatbot FastAPI 🤖

An AI-powered chatbot REST API built with FastAPI and Groq LLaMA model.

## Tech Stack
- Python 3.14
- FastAPI
- Groq API (LLaMA 3.3-70b)
- Uvicorn
- Pydantic

## Installation
```bash
pip install fastapi uvicorn groq python-dotenv
```

## Setup
Create `.env` file:


## Run
```bash
uvicorn main:app --reload
```

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API status |
| POST | /chat | Send message to AI |

## Usage
```json
{
  "text": "Hello AI!",
  "user": "Ali"
}
```