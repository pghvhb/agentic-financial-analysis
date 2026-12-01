import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Read API configuration
api_key = os.getenv("LLM_API_KEY")
base_url = os.getenv("LLM_BASE_URL")
model = os.getenv("LLM_MODEL")

# Validate configuration
if not all([api_key, base_url, model]):
    raise ValueError("Missing LLM configuration.")

# Initialize the API client
client = OpenAI(
    api_key=api_key,
    base_url=base_url
)

# # # Retrieve available models
# # models = client.models.list()

# # for item in models.data:
# #     print(item.id)

# # # Verify our selected model
# # if model in [item.id for item in models.data]:
# #     print(f"\nSelected model is available: {model}")
# # else:
# #     print(f"\nSelected model is unavailable: {model}")


# # Send a prompt to the LLM
# response = client.chat.completions.create(
#     model=model,
#     messages=[
#         {
#             "role": "system",
#             "content": "You are a financial document analyst."
#         },
#         {
#             "role": "user",
#             "content": "Explain the difference between revenue and net income."
#         }
#     ]
# )

# # Extract the generated response
# # print(response.choices[0].message.content)
# print(response.model_dump_json(indent=2))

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