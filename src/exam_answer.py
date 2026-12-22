
import time

from config import get_gemini_client, GEMINI_MODEL


class ExamAnswerGenerator:

    def __init__(self):
        self.client = get_gemini_client()

    def generate_answer(self, question, documents=None):

        context = ""

        if documents:
            context = "\n\n".join(
                document["text"] for document in documents
            )

        prompt = f"""
You are an experienced university professor.

Generate a well-structured answer for the following exam question.

QUESTION:
{question}

DOCUMENT CONTEXT:
{context if context else "No document context provided."}

ANSWER REQUIREMENTS:
1. Write an answer suitable for 7 to 8 marks.
2. Start with a clear introduction.
3. Explain the concept using headings.
4. Include important points in bullet form.
5. Include a suitable real-world example.
6. Add a simple text-based diagram wherever relevant.
7. Include advantages and applications wherever relevant.
8. End with a short conclusion.
9. If document context is provided, prioritize it and do not invent document-specific facts.

Write the answer in simple, student-friendly language.
"""

        # Retry Gemini request up to 3 times
        for attempt in range(3):

            try:
                response = self.client.models.generate_content(
                    model=GEMINI_MODEL,
                    contents=prompt
                )

                if response.text:
                    return response.text

                return "Gemini returned an empty response. Please try again."

            except Exception as e:

                error_message = str(e)

                if "503" in error_message or "UNAVAILABLE" in error_message:

                    if attempt < 2:
                        time.sleep(3 * (attempt + 1))
                        continue

                    return (
                        "Gemini is currently experiencing high demand. "
                        "Please wait a few minutes and try again."
                    )

                return f"Exam answer generation failed: {error_message}"

        return "Unable to generate the exam answer. Please try again."
