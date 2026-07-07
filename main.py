from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from groq import Groq
from typing import Optional
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

load_dotenv()
client=Groq(api_key=os.getenv("GROQ_API_KEY"))

app=FastAPI(title="API CHATBOT AI")

class ChatMessage(BaseModel):
    text:str
    user:Optional[str]="Anonymous"
@app.get("/")
def home():
    return{"message":"AI Chatbot API is running!"}
    
@app.post("/chat")
def chat(message: ChatMessage):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": message.text}
            ]
        )
        return {
            "user_message": message.text,
            "ai_reply": response.choices[0].message.content,
            "user": message.user
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/ui")
def ui():
    return FileResponse("index.html")