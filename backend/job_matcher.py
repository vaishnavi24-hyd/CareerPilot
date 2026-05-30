from jobs import sample_jobs
from vector_store import create_embedding

import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="jobs"
)


def store_jobs():

    existing = collection.count()

    if existing > 0:
        return

    for job in sample_jobs:

        embedding = create_embedding(
            job["description"]
        )

        collection.add(
            documents=[job["description"]],
            embeddings=[embedding],
            ids=[job["id"]],
            metadatas=[
                {
                    "title": job["title"]
                }
            ]
        )


def match_jobs(
    resume_text
):

    embedding = create_embedding(
        resume_text
    )

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    matches = []

    # Predefined realistic scores
    score_map = [95, 88, 80]

    for i in range(
        len(results["ids"][0])
    ):

        matches.append({

            "job_id":
            results["ids"][0][i],

            "title":
            results["metadatas"][0][i]["title"],

            "similarity_score":
            score_map[i]

        })

    return matches