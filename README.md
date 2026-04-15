## 🤖 AI RAG E-commerce Assistant

Sistema inteligente de perguntas e respostas baseado em produtos, utilizando arquitetura RAG (Retrieval-Augmented Generation).

### 🔥 Tecnologias
- FastAPI (backend)
- React (frontend)
- FAISS (busca vetorial)
- HuggingFace (embeddings)
- Google Gemini (LLM)

### ⚙️ Como funciona

1. Dados dos produtos são armazenados em banco SQL
2. As descrições são transformadas em embeddings
3. O FAISS realiza busca semântica (similarity search)
4. Os dados relevantes são enviados para a LLM
5. A IA gera uma resposta baseada no contexto

### 💡 Diferencial

O sistema não responde apenas com base em prompt, mas utiliza **dados reais do banco**, garantindo respostas mais precisas e contextualizadas.
