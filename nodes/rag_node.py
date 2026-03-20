'''def rag_node(state):
    # Dummy PDF retrieval
    context = "This PDF discusses AI fundamentals and applications."
    return {**state, "context": context}
'''



import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings # Local & Free

def rag_node(state):
   
   pdf_path = "sample.pdf"
   if not os.path.exists(pdf_path):
        return {**state, "context": "PDF file not found."}

   loader = PyPDFLoader(pdf_path)
   docs = loader.load()
   splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
   chunks = splitter.split_documents(docs)

    # Groq doesn't have an embedding model, so we use HuggingFace (runs on your CPU/GPU)
   embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    # Initialize VectorDB
   vectordb = Chroma.from_documents(chunks, embeddings)

   question = state.get("question", "")
   results = vectordb.similarity_search(question, k=2)
   context = " ".join([doc.page_content for doc in results])

   return {**state, "context": context}
