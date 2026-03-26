from .loader import load_pdf
from .splitter import split_docs
from .embedder import get_embeddings, model
from .vector_store import VectorStore

class PDFChatbot:
    def __init__(self):
        self.store = None

    def process_pdf(self, file_path):
        docs = load_pdf(file_path)
        chunks = split_docs(docs)

        texts = [chunk.page_content for chunk in chunks]
        embeddings = get_embeddings(texts)

        self.store = VectorStore(len(embeddings[0]))
        self.store.add(embeddings, texts)

    def ask(self, query):
        query_embedding = model.encode(query)
        results = self.store.search(query_embedding)
        return "\n\n".join(results)