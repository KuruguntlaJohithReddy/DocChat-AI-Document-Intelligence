import chromadb

client = chromadb.PersistentClient(path="chroma_db")

def get_or_create_collection(name="documents"):
    return client.get_or_create_collection(name=name)

def store_chunks(chunks, doc_name):
    collection = get_or_create_collection()
    ids = [f"{doc_name}_chunk_{i}" for i in range(len(chunks))]
    collection.upsert(
        documents=chunks,
        ids=ids
    )

def search_chunks(query, n_results=5):
    collection = get_or_create_collection()
    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )
    return results['documents'][0]