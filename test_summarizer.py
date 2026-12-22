
from src.summarizer import DocumentSummarizer

try:
    documents = [
        {
            "text": """
            Artificial Intelligence is a branch of computer science
            that focuses on creating intelligent machines.

            Machine Learning is a subset of AI that enables computers
            to learn from data without explicit programming.

            Deep Learning is a subset of Machine Learning that uses
            neural networks with multiple layers.
            """,
            "source": "AI_notes.pdf",
            "page": 1
        }
    ]

    summarizer = DocumentSummarizer()

    summary = summarizer.summarize(
        documents,
        summary_type="detailed"
    )

    print("DOCUMENT SUMMARIZATION SUCCESSFUL!")
    print("\nGENERATED SUMMARY:\n")
    print(summary)

except Exception as e:
    print("SUMMARIZER TEST FAILED!")
    print(e)
