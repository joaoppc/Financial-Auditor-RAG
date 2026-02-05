import fitz
import os
from langchain_core.documents import Document


class FundIngestion:
    def __init__(self, data_folder="data"):
        current_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_path = os.path.join(current_dir, "..", data_folder)
        self.data_path = os.path.normpath(self.data_path)

    def extract_text(self, file_name):
        path = os.path.join(self.data_path, file_name)
        
        if not os.path.exists(path):
            print(f"Erro: Arquivo {file_name} não encontrado em {self.data_path}")
            return []

        documents = []
        try:
            with fitz.open(path) as doc:
                for page_num, page in enumerate(doc):
                    text = page.get_text()
                    metadata = {
                        "source": file_name,
                        "page": page_num + 1,
                        "char_count": len(text)
                    }
                    documents.append(Document(page_content=text, metadata=metadata))
            print(f"{file_name} processado: {len(documents)} páginas.")
        except Exception as e:
            print(f"Falha ao ler {file_name}: {e}")
            
        return documents
    

if __name__ == "__main__":
    ingestor = FundIngestion()
    docs = ingestor.extract_text("regulamento_jgp.pdf")