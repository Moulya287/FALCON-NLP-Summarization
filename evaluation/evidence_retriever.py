import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class EvidenceRetriever:

    def split_into_sentences(self, text):

        sentences = re.split(
            r'(?<=[.!?])\s+',
            text.strip()
        )

        sentences = [
            sentence.strip()
            for sentence in sentences
            if len(sentence.strip()) > 10
        ]

        return sentences

    def retrieve(self, article, claim, top_k=3):

        sentences = self.split_into_sentences(article)

        if not sentences:
            return []

        documents = sentences + [claim]

        vectorizer = TfidfVectorizer(
            stop_words="english"
        )

        matrix = vectorizer.fit_transform(documents)

        similarities = cosine_similarity(
            matrix[-1],
            matrix[:-1]
        )[0]

        ranked_indices = similarities.argsort()[::-1]

        evidence = []

        for index in ranked_indices[:top_k]:

            evidence.append({
                "sentence": sentences[index],
                "score": float(similarities[index])
            })

        return evidence