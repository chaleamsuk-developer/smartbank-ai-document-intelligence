
from uuid import uuid4

from langchain_core.documents import Document

from app.repositories.vector_store import (
    add_chunks,
    search_chunks,
    delete_document,
)


def test_chroma_vector_store():
    # สร้าง ID สำหรับข้อมูลทดสอบแต่ละครั้ง
    test_document_id = f"test-{uuid4()}"

    # ข้อความตัวอย่างสำหรับทดสอบ
    chunks = [
        Document(
            page_content="Personal loan interest rate is 15% per year.",
            metadata={
                "document_id": test_document_id,
                "filename": "test_personal_loan.txt",
                "page": 1,
            },
        ),
        Document(
            page_content="Customers can repay the loan within 12 to 60 months.",
            metadata={
                "document_id": test_document_id,
                "filename": "test_personal_loan.txt",
                "page": 2,
            },
        ),
        Document(
            page_content="Applicants must be at least 20 years old.",
            metadata={
                "document_id": test_document_id,
                "filename": "test_personal_loan.txt",
                "page": 3,
            },
        ),
    ]

    try:
        # 1. บันทึกข้อความและสร้าง Embeddings ลง ChromaDB
        add_chunks(chunks)
        print("1. Documents added to ChromaDB successfully")

        # 2. ค้นหาข้อมูลด้วยคำถาม
        question = "What is the personal loan interest rate?"

        results = search_chunks(question, top_k=3)

        print("\n2. Search Results:")

        for index, (doc, distance) in enumerate(results, start=1):
            print(f"\nResult {index}")
            print("Content:", doc.page_content)
            print("Filename:", doc.metadata.get("filename"))
            print("Page:", doc.metadata.get("page"))
            print("Distance:", distance)

        # 3. ตรวจสอบว่าค้นพบเอกสาร
        assert len(results) > 0, "No matching documents found"

        # ตรวจสอบว่าข้อความเรื่องดอกเบี้ยอยู่ในผลลัพธ์
        found = any(
            "15%" in doc.page_content
            for doc, distance in results
        )

        assert found, "Expected interest rate document was not found"

        print("\n3. ChromaDB Vector Search Test PASSED")

    finally:
        # ลบเฉพาะข้อมูลทดสอบของรอบนี้
        delete_document(test_document_id)
        print("Test documents cleaned up")


if __name__ == "__main__":
    test_chroma_vector_store()
