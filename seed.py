import os
from dotenv import load_dotenv
from app.database import engine, SessionLocal
from app.models import Base, Product
# Importamos a lib de embeddings locais (HuggingFace)
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

load_dotenv()

def init_db():
    # 1. Cria tabelas SQL
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    
    # Verifica se já tem dados voce pode aumentar se for preciso
    if db.query(Product).first():
        print("Banco de dados já populado. Pulando inserção SQL...")
    else:
        print("Populando banco SQL...")
        products = [
            Product(
                name="Notebook Gamer X1", 
                category="Eletrônicos", 
                price=4500.00, 
                description="Notebook potente com placa de vídeo RTX 3060, 16GB RAM e SSD de 512GB. Ideal para jogos AAA e renderização."
            ),
            Product(
                name="Smartphone Pro Max", 
                category="Celulares", 
                price=3200.00, 
                description="Smartphone com câmera de 108MP, bateria de longa duração (5000mAh) e tela AMOLED de 120Hz."
            ),
            Product(
                name="Cadeira Ergonômica Office", 
                category="Móveis", 
                price=850.00, 
                description="Cadeira com ajuste de lombar, encosto de cabeça e braços 3D. Revestimento em tela mesh respirável."
            ),
            Product(
                name="Teclado Mecânico RGB", 
                category="Periféricos", 
                price=250.00, 
                description="Teclado mecânico switch blue com iluminação RGB customizável e anti-ghosting em todas as teclas."
            ),
            Product(
                name="Monitor Ultrawide 29", 
                category="Monitores", 
                price=1200.00, 
                description="Monitor 21:9 Full HD IPS, ideal para multitarefas e produtividade. Suporte a HDR10."
            ),
        ]
        db.add_all(products)
        db.commit()
        print("Dados inseridos com sucesso!")
    
    # 2. Geração de Embeddings (LOCAL)
    all_products = db.query(Product).all()
    
    texts = []
    metadatas = []
    
    for p in all_products:

        content = f"Produto: {p.name}. Categoria: {p.category}. Preço: R$ {p.price}. Detalhes: {p.description}"
        texts.append(content)
        metadatas.append({"id": p.id, "name": p.name})

    print("Baixando modelo e gerando embeddings LOCALMENTE (HuggingFace)...")
    print("Isso pode demorar uns 30s na primeira vez...")
    
    # Usa um modelo HuggingFace (roda na CPU)
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")
    
    # Cria o índice
    vector_store = FAISS.from_texts(texts, embeddings, metadatas=metadatas)
    
    # Salva na pasta 'faiss_index_store'
    vector_store.save_local("faiss_index_store")
    print("Sucesso! Índice vetorial salvo em 'faiss_index_store'!")
    
    db.close()

if __name__ == "__main__":
    init_db()