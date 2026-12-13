from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

class DuplicateDetector:

    def __init__(self):

        self.model = SentenceTransformer(
            "all-MiniLM-L6-v2"
        )

    def is_duplicate(
        self,
        text1,
        text2
    ):

        emb1 = self.model.encode(
            [text1]
        )

        emb2 = self.model.encode(
            [text2]
        )

        similarity = cosine_similarity(
            emb1,
            emb2
        )[0][0]

        return similarity > 0.85