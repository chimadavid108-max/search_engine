import re
from collections import defaultdict
from config import STOP_WORDS


class SearchIndex:

    def __init__(self) -> None:
        self._index = {}
    
    @staticmethod
    def tokenize(text: str) -> list[str]:
        result = re.findall(r"\b\w+\b", text.lower())
        return [w for w in result if w not in STOP_WORDS]

    def word_count(self):
        return len(self._index)

    def build_index(self, documents: dict) -> None:
        self._index = defaultdict(set)
        for doc_id, doc in documents.items():
            text = doc["title"] + " " + doc["content"]
            for word in self.tokenize(text):
                self._index[word].add(doc_id)
    
    def search(self, query: str) -> set[str]:
        words = self.tokenize(query)
        if not words:
            return set()

        result_sets = [self._index.get(w, set()) for w in words]
        return set.intersection(*result_sets) if result_sets else set()

    def search_any(self, query: str) -> set:
        words = self.tokenize(query)
        if not words:
            return set()

        result_sets = [self._index.get(w, set()) for w in words]
        return set.union(*result_sets) if result_sets else set()

    def rank_results(self, doc_ids: list, query: str, documents: dict) -> list:
        words = self.tokenize(query)
        scores = []
        for doc_id in doc_ids:
            doc = documents[doc_id]
            full_text = (doc["title"] + " " + doc["content"]).lower()
            score = sum(full_text.count(word) for word in words)
            scores.append((doc_id, score))
        return sorted(scores, key=lambda x: x[1], reverse=True)
