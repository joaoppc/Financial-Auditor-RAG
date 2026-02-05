from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

class FundAuditor:
    def __init__(self, vector_db):
        self.db = vector_db
        # self.llm = ChatGoogleGenerativeAI(
        #             model="gemini-2.0-flash", 
        #             temperature=0,
                 
        #         )
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-flash-latest", 
            temperature=0,
            max_retries=12,
        )

    def ask_question(self, question):
        # 1. Definimos o Template
        template = """Você é um Auditor Financeiro sênior. 
        Responda à pergunta do usuário baseando-se estritamente no contexto fornecido.
        Se não souber, diga que não encontrou no regulamento.

        CONTEXTO:
        {context}

        PERGUNTA: {question}

        RESPOSTA:"""
        
        prompt = ChatPromptTemplate.from_template(template)

        # 2. Configurar o Retriever
        retriever = self.db.as_retriever(search_kwargs={"k": 5})

        # 3. Criar a Chain usando LCEL
        rag_chain = (
            {"context": retriever, "question": RunnablePassthrough()}
            | prompt
            | self.llm
            | StrOutputParser()
        )

        # 4. Executar
        return rag_chain.invoke(question)