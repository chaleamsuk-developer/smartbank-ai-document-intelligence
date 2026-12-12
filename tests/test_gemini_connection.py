
from langchain_google_genai import ChatGoogleGenerativeAI
from app.core.config import settings


def test_gemini_connection():
    model = ChatGoogleGenerativeAI(
        model=settings.chat_model,
        temperature=0,
        google_api_key=settings.google_api_key,
    )

    response = model.invoke(
        "Reply with exactly: Gemini connection successful"
    )

    print("Gemini API Response:")
    print(response.content)


if __name__ == "__main__":
    test_gemini_connection()
