from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from chatbot import get_response

from database import engine, SessionLocal, Base
from models import ChatLog

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    db = SessionLocal()

    chats = db.query(ChatLog).all()

    return templates.TemplateResponse(
    request=request,
    name="index.html",
    context={
        "chats": chats
    }
)


@app.post("/chat")
async def chat(message: str = Form(...)):

    response = get_response(message)

    db = SessionLocal()

    new_chat = ChatLog(
        user_message=message,
        bot_response=response
    )

    db.add(new_chat)

    db.commit()

    return {
        "response": response
    }