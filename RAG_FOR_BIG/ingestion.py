import os
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import CharacterTextSplitter
# from langchain_openai import 
# other embedding models without key can be used here as well
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from dotenv import load_dotenv

load_dotenv()

def ingest_documents(directory_path: str, collection_name: str, persist_directory: str = "./chroma_db"):
    # 1️⃣ Load documents
    if os.path.isfile(directory_path):
        loader = TextLoader(directory_path, encoding="utf-8")
    elif os.path.isdir(directory_path):
        loader = DirectoryLoader(directory_path, glob="**/*.txt", show_progress=True)
    else:
        raise ValueError(f"Expected file or directory, got: '{directory_path}'")

    documents = loader.load()

    # 2️⃣ Split documents into chunks
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    docs = text_splitter.create_documents([doc.page_content for doc in documents])
    #add progress bat here if needed
    for i, doc in enumerate(docs):
        print(f"Chunk {i+1}/{len(docs)}: {doc.page_content[:10]}...")  # Print first 100 chars of each chunk


    # 3️⃣ Create embeddings and store in ChromaDB
    #store embeddig in local chromaDB

    embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
    vectorstore = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        persist_directory=persist_directory, 
        collection_metadata={"hnsw:space": "cosine"}
    )  # Smaller, faster model
    # db = Chroma.from_documents(docs, embeddings, collection_name=collection_name)

    print(f"Ingested {len(docs)} chunks into collection '{collection_name}' in ChromaDB at '{persist_directory}'")

ingest_documents("./myfile.txt", "job_descriptions_collection")


