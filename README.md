# Financial Auditor RAG 

Este projeto implementa um sistema de **Retrieval-Augmented Generation (RAG)** de nível industrial para auditoria e análise de relatórios financeiros e documentos regulatórios.

A solução permite que analistas financeiros interajam com grandes volumes de documentos não estruturados (PDFs), extraindo insights precisos com citações diretas das fontes, reduzindo drasticamente o tempo de análise e o risco de alucinações de modelos de IA.

## 🛠️ Tech Stack
- **Linguagem:** Python 3.11+
- **Orquestração de IA:** LangChain
- **Modelos:** Google Gemini 1.5 Flash
- **Banco Vetorial:** ChromaDB (Persistência local)
- **Extração de Dados:** PyMuPDF / Unstructured
- **Interface:** Streamlit / FastAPI
- **DevOps:** Poetry, Docker, Logging Robusto

## 🏗️ Arquitetura do Sistema
1. **Ingestão:** Pipeline de ETL para extração de texto e metadados de PDFs financeiros.
2. **Processamento:** Estratégia de Chunking Recursivo para preservação de contexto semântico.
3. **Embeddings:** Vetorização de alta performance para busca semântica.
4. **RAG Chain:** Camada de raciocínio com filtros de segurança e validação de fontes.

## 🚀 Como este projeto resolve dores reais?
No setor de Wealth Management, a precisão é inegociável. Este sistema foca em:
- **Citação de Fontes:** Toda resposta aponta o documento e a página de origem.
- **Redução de Alucinações:** System prompts rigorosos para garantir fidelidade aos dados.
- **Escalabilidade:** Arquitetura modular preparada para integração com Data Warehouses.