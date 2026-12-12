from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

def test_split_documents():
    splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=20)
    chunks = splitter.split_documents([Document(page_content="bank policy " * 50)])
    assert len(chunks) > 1
    assert all(chunk.page_content for chunk in chunks)
