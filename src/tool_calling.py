import os
import json

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ConfigDict, ValidationError

class ProfitMarginArguments(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid",
        allow_inf_nan=False
    )

    revenue: float
    net_income: float

def calculate_net_profit_margin(
    revenue: float,
    net_income: float
) -> float:

    if revenue == 0:
        raise ValueError("Revenue cannot be zero.")

    return (net_income / revenue) * 100


def execute_tool_call(tool_call):

    function_name = tool_call.function.name

    if function_name != "calculate_net_profit_margin":
        return {
            "error": f"Unknown tool: {function_name}"
        }

    try:
        arguments = ProfitMarginArguments.model_validate_json(
            tool_call.function.arguments
        )

        result = calculate_net_profit_margin(
            **arguments.model_dump()
        )

        return {
            "net_profit_margin": result,
            "unit": "percent"
        }

    except (ValidationError, ValueError) as error:
        return {
            "error": str(error)
        }


# result = calculate_net_profit_margin(
#     revenue=2500000,
#     net_income=420000
# )

# print(f"Net profit margin: {result:.2f}%")


tools = [
    {
        "type": "function",
        "function": {
            "name": "calculate_net_profit_margin",
            "description": (
                "Calculate net profit margin as a percentage using revenue and net income."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "revenue": {
                        "type": "number",
                        "description": "Total company revenue."
                    },
                    "net_income": {
                        "type": "number",
                        "description": "Company net income."
                    }
                },
                "required": ["revenue", "net_income"],
                "additionalProperties": False
            }
        }
    }
]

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

    messages = [
        {
            "role": "system",
            "content": (
                # "You are a financial analyst. "
                # "Use the available tools for financial calculations. "
                # "Do not invent missing financial figures."
                "You are a financial analyst. "
                "Use the available tools for financial calculations. "
                "Do not invent missing financial figures. "
                "Ask for clarification when required information "
                "is unavailable. "
                "Treat tool results as authoritative for the "
                "requested calculation. "
                "If a tool returns an error, explain the error "
                "without inventing or estimating a result. "
                "Do not reinterpret undefined mathematical "
                "operations as infinity."
            )
        },
        {
            "role": "user",
            "content": (
                # # # # "A company reported revenue of 2500000 "
                # # # # "and net income of 420000. "
                # # # # "What is its net profit margin?"
                # # # "What is net profit margin?"
                # # "A company reported revenue of 2500000. "
                # # "What is its net profit margin?"
                # "A company reported zero revenue "
                # "and a net loss of 50000. "
                # "Calculate its net profit margin."
                "A company reported revenue of 2500000 "
                "and a net loss of 420000. "
                "What is its net profit margin?"

            )
        }
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        tools=tools,
        tool_choice="auto",
        temperature=0.2,
        max_completion_tokens=1024
    )

    message = response.choices[0].message

    print("\n--- LLM Response ---")
    print(message.model_dump_json(indent=2))

    print("\n--- Finish Reason ---")
    print(response.choices[0].finish_reason)


    if message.tool_calls:

        messages.append({
            "role": "assistant",
            "content": message.content,
            "tool_calls": [
                {
                    "id": call.id,
                    "type": "function",
                    "function": {
                        "name": call.function.name,
                        "arguments": call.function.arguments
                    }
                }
                for call in message.tool_calls
            ]
        })

        for tool_call in message.tool_calls:

            tool_result = execute_tool_call(tool_call)

            print("\n--- Tool Execution Result ---")
            print(json.dumps(tool_result, indent=2))

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(tool_result)
            })

        final_response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.2,
            max_completion_tokens=1024
        )

        print("\n--- Final Answer ---")
        print(final_response.choices[0].message.content)

    else:
        print("\n--- Direct Answer ---")
        print(message.content)
