from langchain_community.vectorstores import Chroma

class VectorManager:
    def __init__(self, embeddings, persist_directory="./chroma_db"):
        self.embeddings = embeddings
        self.persist_directory = persist_directory

    def create_store(self, chunks):
        print(f"Guardando {len(chunks)} pedaços no banco de dados vetorial...")
        vector_db = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=self.persist_directory
        )
        print("Banco de dados criado e persistido localmente.")
        return vector_db

    def get_store(self):
        # Carrega o banco existente do disco
        return Chroma(
            persist_directory=self.persist_directory,
            embedding_function=self.embeddings
        )