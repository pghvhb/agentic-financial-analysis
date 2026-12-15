import os
from dotenv import load_dotenv
from openai import OpenAI

if __name__ == "__main__":
    load_dotenv()

    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    model = os.getenv("LLM_MODEL")

    if not all([api_key, base_url, model]):
        raise ValueError("Missing LLM configuration.")

    client = OpenAI(
        api_key=api_key,
        base_url=base_url
    )

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": "You are a financial document analyst. "
                           "Provide concise, factual answers."
            },
            {
                "role": "user",
                "content": "Explain the difference between revenue "
                           "and net income in three sentences."
            }
        ],
        temperature=1.0,
        max_completion_tokens=1024
    )

    print("\n--- Generated Answer ---")
    print(response.choices[0].message.content)

    print("\n--- Token Usage ---")
    print(response.usage.model_dump_json(indent=2))

    print("\n--- Finish Reason ---")
    print(response.choices[0].finish_reason)
