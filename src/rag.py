import os

from dotenv import load_dotenv
from openai import OpenAI

from document_retrieval import retrieve

os.environ["TOKENIZERS_PARALLELISM"] = "false"

load_dotenv()

client = OpenAI(
    api_key=os.getenv("LLM_API_KEY"),
    base_url=os.getenv("LLM_BASE_URL")
)

MODEL_NAME = os.getenv("LLM_MODEL")

def rewrite_query(question: str) -> str:

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "Rewrite the user's question as a concise search query "
                    "for a bank's annual report. "
                    "For bank-wide financial metrics, include terms such as "
                    "consolidated financial statements or financial highlights. "
                    "Preserve the financial metric and relevant years. "
                    "Return only search terms, without explanations."
                    "Use explicitly reported financial metrics. "
                    "Do not derive or calculate missing financial figures. "
                    "For bank revenue, use reported total revenue, "
                    "not gross interest and dividend income. "
                    "If an explicitly reported figure is unavailable, "
                    "state that it is unavailable. "
                )
            },
            {
                "role": "user",
                "content": question
            }
        ],
        temperature=0,
        max_completion_tokens=512
    )

    return response.choices[0].message.content.strip()

def answer_question(question: str) -> str:

    search_query = rewrite_query(question)

    print(f"\nRewritten query: {search_query}")

    results = retrieve(search_query, top_k=10)
    
    context = "\n\n".join(
        f"[PDF Page {result['page_number']}]\n"
        f"{result['text']}"
        for result in results
    )

    # print("\n--- Retrieved Context ---")
    # print(context)

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a financial document analyst. "
                    "Answer using only the provided context. "
                    "Cite the PDF page numbers supporting your answer. "
                    "If the context is insufficient, say so. "
                    "Do not invent information."
                    "Distinguish consolidated bank results from individual business segment results. "
                    "Do not use segment-level figures to answer bank-wide financial questions. "
                    "If a financial figure's scope is unclear, "
                    "do not assume it represents consolidated bank results."
                )
            },
            {
                "role": "user",
                "content": (
                    f"Context:\n{context}\n\n"
                    f"Question:\n{question}"
                )
            }
        ],
        temperature=0.2,
        max_completion_tokens=1024
    )

    return response.choices[0].message.content


if __name__ == "__main__":

    question = input("Enter your question: ")

    answer = answer_question(question)

    print("\n--- Answer ---")
    print(answer)