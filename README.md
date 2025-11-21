# Chat RAG (FastAPI + React)
## O que já foi implementado
- Backend em `FastAPI` exposto em `app/main.py` com endpoint `/` e `/chat`.
- Pipeline RAG: extração de descrições do banco SQL (SQLite via SQLAlchemy), geração de embeddings locais (HuggingFace), armazenamento e busca vetorial com `FAISS` (`faiss_index_store`).
- `seed.py` que popula a tabela `products` e cria o índice FAISS a partir das descrições.
- `rag_engine.py` que carrega o índice FAISS, realiza similarity search e chama a LLM (Google Gemini via `langchain-google-genai`) para gerar respostas.
- Frontend em React (Vite) em `frontend/` com `frontend/src/App.jsx` que envia perguntas ao endpoint `/chat` e exibe respostas.

## Arquivos principais
- `app/main.py` — servidor FastAPI e endpoint `/chat`.
- `app/rag_engine.py` — lógica RAG (carrega embeddings, FAISS e LLM).
- `app/database.py`, `app/models.py` — configuração do banco e modelos SQLAlchemy.
- `seed.py` — popula o DB e gera `faiss_index_store` (embeddings locais).
- `frontend/` — aplicação React (Vite) que consome a API.

## Pré-requisitos
- Python 3.10+
- Node.js + npm
- Internet para baixar modelos HuggingFace (~471 MB para o modelo usado)

## Variáveis de ambiente
- Crie um arquivo `.env` na raiz do projeto (já existente neste repositório) com a variável:

```
GOOGLE_API_KEY=suachaveaqui
```

OBS: Não comite sua chave no repositório público. Use GitHub Secrets quando for publicar.

## Instalação e execução (Windows PowerShell)

1) Instalar dependências Python (no diretório do projeto — onde está o `requirements.txt`):

```powershell
Set-Location -Path 'C:\Users\Júlia Stefany\Downloads\backend'
pip install -r requirements.txt
```

2) Se o `seed.py` falhar por falta de `sentence-transformers`, instale:

```powershell
pip install sentence-transformers
```

3) Rodar `seed.py` para criar o banco SQLite (`sql_app.db`) e gerar o índice FAISS em `faiss_index_store`.

```powershell
python seed.py
```

IMPORTANTE: na primeira execução o script baixa o modelo HuggingFace usado para embeddings. Isso pode levar alguns minutos dependendo da sua conexão.

4) Iniciar o backend FastAPI:

```powershell
# a partir da raiz do projeto
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

5) Iniciar o frontend (em outra janela/terminal):

```powershell
Set-Location -Path 'C:\Users\Júlia Stefany\Downloads\backend\frontend'
npm install
npm run dev
```

Depois disso:
- Frontend (Vite): http://localhost:5173/
- Backend API: http://127.0.0.1:8000/
- Endpoint de chat (POST): `http://127.0.0.1:8000/chat` (o `App.jsx` já aponta para este endpoint)

Exemplo (curl) de chamada ao endpoint `/chat`:

```powershell
curl -X POST "http://127.0.0.1:8000/chat" -H "Content-Type: application/json" -d '{"message":"Qual o notebook mais barato?"}'
```

## O fluxo esperado
- Usuário pergunta no frontend (React).
- Backend recebe a pergunta (`/chat`) e o `rag_engine` realiza:
  - Retrieval: busca os trechos mais relevantes no índice FAISS (k=3).
  - Engenharia de prompt: concatena o contexto recuperado ao prompt que será enviado para a LLM.
  - Generation: chama a LLM (Google Gemini via `langchain-google-genai`) e retorna a resposta.
- Frontend exibe a resposta quando a requisição retorna.

## Observações e limitações
- Streaming em tempo real (token-a-token) NÃO está implementado. O frontend recebe a resposta completa de forma síncrona. Se quiser streaming, recomenda-se implementar SSE ou WebSockets no backend e adaptar o frontend.
- O índice FAISS é salvo localmente em `faiss_index_store` por `seed.py`. Se adicionar/alterar produtos no DB, rode `seed.py` novamente para reindexar.
- A dependência `HuggingFaceEmbeddings` usada no código pode emitir um aviso de depreciação em versões mais recentes do LangChain; a alternativa é usar `langchain-huggingface` (ver documentação do LangChain).

## Testes
- `pytest` está listado em `requirements.txt` mas o repositório não contém testes automáticos ainda.
- Recomendo adicionar ao menos dois testes básicos em `tests/`:
  - `test_seed_and_index.py`: garantir que `seed.py` criou `faiss_index_store` e populou o DB.
  - `test_chat_endpoint.py`: usar `fastapi.testclient` ou `httpx` para testar `POST /chat`.

---

## Entrevista (formato pergunta e resposta)

**Entrevistador:** O que é o Google Gemini e como ele é usado neste projeto?

**Entrevistado:** O Google Gemini é uma família de modelos de linguagem generativa da Google. Eu o uso aqui como a LLM responsável por transformar o contexto recuperado (os trechos mais relevantes do índice FAISS) em uma resposta natural para o usuário. Na prática eu monto um prompt que contém apenas as informações recuperadas e a pergunta do usuário, e envio esse prompt para o Gemini via `langchain-google-genai`. Mantive uma temperatura baixa para priorizar respostas factuais e reduzir a chance de o modelo "inventar" informações.

**Entrevistador:** Pode descrever a loja de eletrônicos que está no projeto?

**Entrevistado:** Sim  a loja é um dataset simples armazenado em SQLite com itens típicos de uma loja de eletrônicos, por exemplo `Notebook Gamer X1`, `Smartphone Pro Max`, `Cadeira Ergonômica Office`, `Teclado Mecânico RGB` e `Monitor Ultrawide 29`. Cada produto tem nome, categoria, preço e uma `description` detalhada que é a fonte usada para gerar embeddings. Essas descrições permitem ao sistema responder perguntas sobre especificações, características e diferenças entre produtos.

**Entrevistador:** Como eu faço para baixar e usar o projeto? O que eu preciso fazer após o download?

**Entrevistado:** Depois de clonar/baixar o repositório, siga estes passos (resumo em primeira pessoa):

1. Eu crio o arquivo `.env` com a minha `GOOGLE_API_KEY`.
2. Eu instalo as dependências Python com `pip install -r requirements.txt`. Se faltar `sentence-transformers`, eu instalo com `pip install sentence-transformers`.
3. Eu executo `python seed.py` — esse passo baixa um modelo HuggingFace para embeddings (pode ser grande) e cria `faiss_index_store`.
4. Eu levanto o backend com `uvicorn app.main:app --reload --host 127.0.0.1 --port 8000`.
5. Em outra janela eu vou para `frontend/`, rodo `npm install` e `npm run dev` e abro `http://localhost:5173/`.

Depois disso eu posso perguntar pelo chat e o backend fará a busca no SQL + retrieval vetorial e usará o Gemini para gerar a resposta.
