from os import getenv
import os
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain_text_splitters import CharacterTextSplitter
# from langchain_openai import 
# other embedding models without key can be used here as well
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

OLLAMA_URL = getenv("OLLAMA_URL", "http://localhost:11434/v1")
MODEL_NAME = getenv("OLLAMA_MODEL_NAME", "llama3:latest")
SYSTEM_PROMPT = '''You are a professional resume optimization agent.'''

def llm_call(prompt):
    import requests
    from requests import RequestException

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
    }

    from urllib.parse import urlparse

    configured = OLLAMA_URL.rstrip("/")
    parsed = urlparse(configured)
    root = f"{parsed.scheme}://{parsed.netloc}" if parsed.scheme and parsed.netloc else configured

    # Try endpoints relative to both the configured URL and the root host
    candidates = [
        "/api/generate",
        "/generate",
        "/api/v1/generate",
        "/v1/generate",
        "/api",
        "",
    ]

    tried = []
    last_exc = None

    # Build list of URLs to try: first try using the configured base, then the host root
    bases_to_try = [configured]
    if root != configured:
        bases_to_try.append(root)

    for base in bases_to_try:
        for cand in candidates:
            url = base + cand
            tried.append(url)
            try:
                resp = requests.post(url, json=payload, timeout=30)
            except RequestException as e:
                last_exc = e
                continue

            if resp.status_code >= 400:
                last_exc = RequestException(f"{resp.status_code} {resp.reason} for url: {url}")
                continue

            try:
                data = resp.json()
            except ValueError:
                return resp.text

            if isinstance(data, dict):
                if "response" in data:
                    return data["response"]
                if "text" in data:
                    return data["text"]
                if "choices" in data and data["choices"]:
                    first = data["choices"][0]
                    if isinstance(first, dict):
                        if "text" in first:
                            return first["text"]
                        if "message" in first and isinstance(first["message"], dict):
                            return first["message"].get("content") or str(first)
                    return str(first)

            return str(data)

    msg = (
        "Failed to call Ollama generate endpoint. Tried URLs: "
        + ", ".join(tried)
        + ".\nLast error: "
        + (str(last_exc) if last_exc is not None else "<no exception recorded>")
    )
    raise RuntimeError(msg)

#prompt to embedding model 

def get_embedding(text):
    #split text into chunks 
    text_splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = text_splitter.split_text(text)
    for i, chunk in enumerate(chunks):
        print(f"Chunk {i+1}/{len(chunks)}: {chunk[:10]}...")  # Print first 100 chars of each chunk

    #get embeddings for each chunk
    embeddings_model = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')  # Smaller, faster model
    embeddings = embeddings_model.embed_documents(chunks)
    return embeddings

def rerank_documents(query, docs):
    """Score docs with the LLM and return texts sorted by score (desc)."""
    scored = []
    for doc in docs:
        score_prompt = (
            f"Rate the relevance of the following document to this query on a scale 0-1.\n\n"
            f"Query: {query}\n\nDocument:\n{doc.page_content}\n\nScore (0-1):"
        )
        try:
            score_text = llm_call(score_prompt).strip()
            score = float(score_text.split()[0])
        except Exception:
            score = 0.0
        scored.append((score, doc))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [d.page_content for _, d in scored]

# modify retrieve_relevant_chunks to optionally rerank
def retrieve_relevant_chunks(query, persistent_directory, embedding_model, rerank=False):
    db = Chroma(
        persist_directory=persistent_directory,
        embedding_function=embedding_model,
        collection_metadata={"hnsw:space": "cosine"}
    )

    retriever = db.as_retriever(search_kwargs={"k": 10})
    relevant_docs = retriever.invoke(query)
    if rerank:
        return rerank_documents(query, relevant_docs)
    return [doc.page_content for doc in relevant_docs]


# put all together
# we have stored the embeddings and the chunks in the previous step, now we can retrieve the relevant chunks for a given query and pass it to the llm for further processing
def process_query(query, persistent_directory, embedding_model):
    relevant_chunks = retrieve_relevant_chunks(query, persistent_directory, embedding_model)
    context = "\n\n".join(relevant_chunks)
    prompt = f"Given the following context:\n{context}\n\nAnswer the following query:\n{query}"
    response = llm_call(prompt)
    return response

if __name__ == "__main__":
    response = process_query(

        "What are the key skills required for a data scientist role?",
        './chroma_db',
        HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')
    )
    print(response)

