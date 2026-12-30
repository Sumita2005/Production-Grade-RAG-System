from fastapi import FastAPI
from pydantic import BaseModel

from generator import generate_answer


app = FastAPI(title="Production RAG Assistant")


class Question(BaseModel):
    question: str


@app.get("/")
def root():
    return {"message": "Production RAG Assistant API is running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/ask")
def ask_question(request: Question):
    answer = generate_answer(request.question)

    return {
        "question": request.question,
        "answer": answer
    }