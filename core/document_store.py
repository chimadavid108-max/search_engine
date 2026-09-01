from exceptions import DocumentNotFoundError


class DocumentStore:

    def __init__(self) -> None:
        self.__docs   = {}

    def add_document(self, doc_id: str, title: str, content: str) -> dict:
        if not title.strip() or not content.strip():
            raise ValueError("Document must have a title and content.")
        self.__docs[doc_id] = {"title": title, "content": content}
        return self.__docs[doc_id]

    def get_document(self, doc_id: str) -> dict:
        if doc_id not in self.__docs:
            raise DocumentNotFoundError(f"Invalid ID '{doc_id}'")
        return self.__docs[doc_id]

    def all_documents(self) -> dict:
        return self.__docs

    def documents_count(self) -> int:
        return len(self.__docs)
