from config import get_gemini_client, GEMINI_MODEL

try:
    client = get_gemini_client()

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents="Explain artificial intelligence in two sentences."
    )

    print("Gemini API is working!")
    print(response.text)

except Exception as e:
    print("Gemini API Error:")
    print(e)