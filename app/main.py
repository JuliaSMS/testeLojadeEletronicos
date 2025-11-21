from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from .rag_engine import rag_engine

app = FastAPI(title="API de Vendas com RAG")

# Configuração de CORS (Para o React conseguir acessar)
origins = [
    "http://localhost:5173",
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modelo de dados para receber o JSON
class ChatRequest(BaseModel):
    message: str

@app.get("/")
def read_root():
    return {"status": "online", "message": "API RAG rodando!"}

@app.post("/chat")
def chat_endpoint(request: ChatRequest):
    try:
        print(f"Recebendo pergunta: {request.message}")
        resposta = rag_engine.get_response(request.message)
        return {"response": resposta}
    except Exception as e:
        print(f"Erro no chat: {e}")
        raise HTTPException(status_code=500, detail=str(e))