from langchain_text_splitters import RecursiveCharacterTextSplitter

class FundProcessor:
    def __init__(self, chunk_size=1000, chunk_overlap=150):
        # chunk_size: tamanho de cada pedaço de texto
        # chunk_overlap: o quanto um pedaço "repete" do anterior (evita quebra de contexto)
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", ".", " ", ""]
        )

    def process_documents(self, documents):
        chunks = self.splitter.split_documents(documents)
        print(f"Texto dividido em {len(chunks)} pedaços.")
        return chunks