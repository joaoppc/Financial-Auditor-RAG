import os
from dotenv import load_dotenv
from ingestion import FundIngestion
from processing import FundProcessor
from vector_store import VectorManager
from auditor import FundAuditor
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

def main():
    # 1. Configurações Iniciais
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004",
        max_retries=10
    )
    vector_mgr = VectorManager(embeddings)
    
    # 2. Verificação do Banco de Dados
    # Se a pasta chroma_db já existe, não precisamos processar o PDF de novo
    if os.path.exists("./chroma_db"):
        print("Carregando banco de dados existente...")
        db = vector_mgr.get_store()
    else:
        print("Processando novo documento...")
        ingestor = FundIngestion()
        raw_docs = ingestor.extract_text("regulamento_jgp.pdf")
        
        if not raw_docs:
            return

        processor = FundProcessor()
        chunks = processor.process_documents(raw_docs)
        db = vector_mgr.create_store(chunks)

    # 3. Inicializa o Auditor
    auditor = FundAuditor(db)

    print("\nSistema de Auditoria RAG Ativo!")
    print("Digite 'sair' para encerrar.\n")

    while True:
        pergunta = input("O que você deseja auditar? ")
        
        if pergunta.lower() == 'sair':
            break
            
        print("\nAnalisando regulamento...")
        try:
            resposta = auditor.ask_question(pergunta)
            print(f"\nRESPOSTA DO AUDITOR:\n{resposta}\n")
        except Exception as e:
            print(f"\nErro ao processar resposta: {e}")
        
        print("-" * 50)

if __name__ == "__main__":
    main()