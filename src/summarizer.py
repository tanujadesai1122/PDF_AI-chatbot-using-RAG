
import time

from config import get_gemini_client, GEMINI_MODEL


class DocumentSummarizer:

    def __init__(self):
        self.client = get_gemini_client()

    def summarize(self, documents, summary_type="detailed"):

        if not documents:
            return "No document content available to summarize."

        # Combine document text
        full_text = "\n\n".join(
            document["text"] for document in documents
        )

        if summary_type == "short":
            instruction = (
                "Create a short summary in 5 to 7 bullet points."
            )
        else:
            instruction = (
                "Create a detailed summary with headings, key points, "
                "important definitions and examples where available."
            )

        prompt = f"""
You are an expert document summarizer.

Summarize the following document.

Instructions:
{instruction}

Use only the information provided in the document.
Do not invent facts.

DOCUMENT:
{full_text}

SUMMARY:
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

                return "Gemini returned an empty summary. Please try again."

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

                return f"Summary generation failed: {error_message}"

        return "Unable to generate summary. Please try again."
