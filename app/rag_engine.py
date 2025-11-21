import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

# Configurações
# OBS: Tem que ser o mesmo modelo usado no seed.py se quiser outro tem que alterar nos 2 campos
EMBEDDING_MODEL = "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
INDEX_PATH = "../faiss_index_store"

class RAGEngine:
    def __init__(self):
        # 1. Carrega a LLM (Gemini Flash é rápido e bom)
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY não encontrada!")
            
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            temperature=0.3, # Baixa criatividade para focar nos fatos, caso vc queira pode aumentar mas acho q assim esta bom 
            google_api_key=api_key
        )

        # 2. Carrega os Embeddings e o Banco Vetorial
        print("Carregando índice vetorial...")
        try:
            self.embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
            # allow_dangerous_deserialization é necessário para carregar arquivos pickle locais confiaveis
            self.vector_store = FAISS.load_local(
                folder_path="faiss_index_store", 
                embeddings=self.embeddings,
                allow_dangerous_deserialization=True
            )
            print("RAG Engine pronto!")
        except Exception as e:
            print(f"ERRO CRÍTICO: Não foi possível carregar o índice FAISS. {e}")
            print("Dica: Você rodou o 'python seed.py' dentro da pasta backend?")
            self.vector_store = None

    def get_response(self, query: str):
        if not self.vector_store:
            return "Erro: O sistema não foi inicializado corretamente (Índice não encontrado)."

        # 1. Retrieval (Busca os 3 trechos mais relevantes)
        docs = self.vector_store.similarity_search(query, k=3)
        
        # Concatena o texto dos documentos recuperados
        context_text = "\n\n".join([doc.page_content for doc in docs])

    
        prompt = f"""
        Você é um assistente de vendas amigável e especialista em tecnologia.
        Responda à pergunta do usuário APENAS com base nas informações abaixo.
        Se a informação não estiver no contexto, diga educadamente que não temos essa informação.
        Não invente preços ou produtos.

        Contexto dos Produtos:
        {context_text}

        Pergunta do Cliente: {query}
        """

        # 3. Generation (Chama o Google Gemini)
        response = self.llm.invoke(prompt)
        return response.content

# Instância global para ser importada no main.py
rag_engine = RAGEngine()