import chromadb
import ollama

# Create ChromaDB client
client = chromadb.PersistentClient(
    path="./chroma_db"
)

# Create collection
collection = client.get_or_create_collection(
    name="resumes"
)


def create_embedding(text):

    response = ollama.embeddings(
        model="nomic-embed-text",
        prompt=text
    )

    return response["embedding"]


def store_resume_embedding(
    resume_text,
    filename
):

    embedding = create_embedding(
        resume_text
    )

    collection.add(
        documents=[resume_text],
        embeddings=[embedding],
        ids=[filename]
    )

    return "Embedding stored successfully"


def search_similar_jobs(
    resume_text
):

    embedding = create_embedding(
        resume_text
    )

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    return results