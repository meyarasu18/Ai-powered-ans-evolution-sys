from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer(
    'all-MiniLM-L6-v2'
)

def calculate_similarity(
        model_answer,
        student_answer):

    emb1 = model.encode(
        [model_answer]
    )

    emb2 = model.encode(
        [student_answer]
    )

    similarity = cosine_similarity(
        emb1,
        emb2
    )[0][0]

    return similarity