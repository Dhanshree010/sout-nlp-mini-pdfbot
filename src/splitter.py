from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

def split_docs(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100
    )
    return splitter.split_documents(documents)

if __name__ == "__main__":
    from loader import load_pdf

    docs = load_pdf("data/sample.pdf")  # should return list[Document]
    chunks = split_docs(docs)
    print(f"Total chunks created: {len(chunks)}")
    print("First chunk preview:\n", chunks[0].page_content[:500])
