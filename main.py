from config import GOOGLE_API_KEY, LANGSMITH_API_KEY, UNSTRUCTURED_API_KEY
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_unstructured import UnstructuredLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path
import os

os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_API_KEY"] = LANGSMITH_API_KEY

os.environ["GOOGLE_API_KEY"] = GOOGLE_API_KEY

if "UNSTRUCTURED_API_KEY" not in os.environ:
    os.environ["UNSTRUCTURED_API_KEY"] = UNSTRUCTURED_API_KEY

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")

embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

vector_store = InMemoryVectorStore(embeddings)

def main():
    pasta = Path("docs")

    file_paths = [str(f) for f in pasta.glob("*") if f.is_file()]

    print(file_paths) #listar arquivos da pasta

    loader = UnstructuredLoader(
        file_paths, 
        partition_via_api=True
    )

    docs = loader.load()
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True,
    )

    all_splits = text_splitter.split_documents(docs)
    vector_store = InMemoryVectorStore(embeddings)
    vector_store.add_documents(all_splits)

    prompt = input("Faça uma pergunta: ")

    results = vector_store.similarity_search(prompt, k=3)
    print(results)

    context = "\n".join([doc.page_content for doc in results])
    response = model.invoke(context + "\n" + "Responda a pergunta: " + prompt)

    print("Resposta:", response.content)

if __name__ == "__main__":
    main()
