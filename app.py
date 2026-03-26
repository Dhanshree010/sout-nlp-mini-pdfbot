from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from src.chatbot import PDFChatbot
import shutil

app = FastAPI()
bot = PDFChatbot()

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
def home():
    with open("templates/index.html") as f:
        return f.read()

@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    file_path = f"data/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    bot.process_pdf(file_path)
    return {"message": "PDF processed successfully"}

@app.post("/ask")
async def ask(query: str = Form(...)):
    answer = bot.ask(query)
    return {"answer": answer}