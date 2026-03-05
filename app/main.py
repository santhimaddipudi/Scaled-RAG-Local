import os
from fastapi import FastAPI
from dotenv import load_dotenv
from app.rag import answer
from app.loadbalance import roundrobin


load_dotenv()

app = FastAPI(title="Sacled RAG Gateway")
backends=os.getenv("BACKENDS").split(",")
lb=roundrobin(backends)

@app.get("/")
def home():
    return {"message":"Welcome to Scaled RAG Gateway"}
@app.post("/query")
async def query(data:dict):
    question=data["question"]
    response,backend=await answer(question,lb)
    return {"answer":response,"backend_used":backend}