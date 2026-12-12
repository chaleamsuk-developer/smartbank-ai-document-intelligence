
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from app.core.config import settings


def test_gemini_embedding():
    assert settings.google_api_key, "GOOGLE_API_KEY is missing"

    embeddings = GoogleGenerativeAIEmbeddings(
        model=settings.embedding_model,
        google_api_key=settings.google_api_key,
    )

    # ทดสอบแปลงข้อความเป็น Vector
    text = "Personal loan interest rate and repayment terms"

    vector = embeddings.embed_query(text)

    print("Embedding Model:", settings.embedding_model)
    print("Vector Dimension:", len(vector))
    print("First 5 Values:", vector[:5])


if __name__ == "__main__":
    test_gemini_embedding()
