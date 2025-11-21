
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

def testar_busca():
    print("--- INICIANDO TESTE DE RETRIEVAL (BUSCA) ---")
    
    # 1. Carrega o modelo de embeddings (o mesmo que usou no seed)
    print("Carregando modelo de embeddings...")
    embeddings = embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    
    # 2. Carrega o índice vetorial que você acabou de criar
    try:
        vector_store = FAISS.load_local("faiss_index_store", embeddings, allow_dangerous_deserialization=True)
        print("Índice FAISS carregado com sucesso!")
    except Exception as e:
        print(f"Erro ao carregar índice: {e}")
        return

    # 3. Faz uma pergunta "difícil" (Semânticamente)
    pergunta = "Quero algo bom para jogar jogos pesados"
    print(f"\nPergunta do usuário: '{pergunta}'")
    
    print("Buscando documentos relevantes...")
    docs = vector_store.similarity_search(pergunta, k=2) # k=2 traz os 2 mais parecidos

    # 4. Mostra o resultado
    print("\n--- RESULTADO DA BUSCA ---")
    for i, doc in enumerate(docs):
        print(f"\nResultado #{i+1}:")
        print(f"Conteúdo: {doc.page_content}")
        print(f"Metadados: {doc.metadata}")

if __name__ == "__main__":
    testar_busca()