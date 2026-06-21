import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class NLPAnalyzer:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words="english")

    # Grammar & fluency 
    def grammar_score(self, text):
        if not text or len(text.strip()) == 0:
            return 0.0
        sentences = re.split(r'[.!?]', text)
        sentences = [s for s in sentences if s.strip()]
        avg_length = np.mean([len(s.split()) for s in sentences])
        if avg_length >= 10:
            return 0.9
        elif avg_length >= 6:
            return 0.7
        elif avg_length >= 3:
            return 0.5
        return 0.3

    # Vocabulary
    def vocabulary_score(self, text):
        words = re.findall(r'\w+', text.lower())
        if len(words) == 0:
            return 0.0
        unique_words = set(words)
        return round(len(unique_words) / len(words), 2)

    # Question–Answer relevance
    def semantic_similarity(self, question, answer):
        if not answer or not question:
            return 0.0
        tfidf = self.vectorizer.fit_transform([question, answer])
        score = cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0]
        return round(score, 2)

    # NLP analysis 
    def analyze(self, question, answer):
        grammar = self.grammar_score(answer)
        vocabulary = self.vocabulary_score(answer)
        relevance = self.semantic_similarity(question, answer)

        return {
            "grammar": grammar,
            "vocabulary": vocabulary,
            "relevance": relevance,

            "nlp_score": round(
                (0.4 * relevance) +
                (0.35 * grammar) +
                (0.25 * vocabulary),
                2
            )
        }
