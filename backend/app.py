from uuid import uuid4
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from AiBrowserAgent import main

from AiBrowserAgent.backend.database import (
    create_tables,
    create_chat,
    get_all_chats,
    add_message,
    get_messages,
    get_chat_title,
    update_chat_title,
)

app = FastAPI()

create_tables()

# -----------------------------------
# CORS
# -----------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -----------------------------------
# Request Model
# -----------------------------------

class UserMessage(BaseModel):
    message: str


# -----------------------------------
# Create New Chat
# -----------------------------------

@app.post("/chat/new")
def new_chat():

    chat_id = str(uuid4())

    create_chat(chat_id)

    return {
        "chat_id": chat_id
    }


# -----------------------------------
# Sidebar Chats
# -----------------------------------

@app.get("/chats")
def get_chats():

    return get_all_chats()


# -----------------------------------
# Load Messages
# -----------------------------------

@app.get("/chat/{chat_id}")
def load_chat(chat_id: str):

    return get_messages(chat_id)


# -----------------------------------
# Send Message
# -----------------------------------

@app.post("/chat/{chat_id}")
def chat(chat_id: str, user: UserMessage):

    # Save user message
    add_message(
        chat_id,
        "user",
        user.message,
    )

    # Update sidebar title if first message
    title = get_chat_title(chat_id)

    if title == "New Chat":

        update_chat_title(
            chat_id,
            user.message[:40],
        )


    assistant_response =main.assistant_reply(user.message,chat_id)


    # Save assistant response
    add_message(
        chat_id,
        "assistant",
        assistant_response,
    )

    # Return entire conversation
    return get_messages(chat_id)