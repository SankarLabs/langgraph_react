import os
from dotenv import load_dotenv
from openai import OpenAI
import json

# Load API key
load_dotenv(override=True)
client = OpenAI()

# --- Define tools manually ---
def find_sum(x: int, y: int) -> int:
    """This function is used to add two numbers and return their sum.
       It takes two integers as input and returns their sum as output."""
    return x + y

def find_product(x: int, y: int) -> int:
    """This function is used to multiply two numbers and return their product.
       It takes two integers as input and returns their product as output."""
    return x * y

tools = {
    "find_sum": find_sum,
    "find_product": find_product
}

# --- System prompt for the agent ---
system_prompt = """You are a Math genius who solves problems using only the provided tools.
The tools you can use are:
1. find_sum(x:int, y:int) - Adds two integers
2. find_product(x:int, y:int) - Multiplies two integers

When solving a problem:
- Think step by step.
- If needed, choose the right tool and output JSON like:
  {"tool": "find_sum", "args": {"x": 5, "y": 10}}
- If you already have the answer, just say it directly.
"""

# --- Agent loop (manual ReAct-style) ---
def run_agent(user_query: str):
    # First, ask the model what to do
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query}
        ]
    )

    assistant_msg = response.choices[0].message.content.strip()

    # Try to parse as JSON (tool call)
    try:
        action = json.loads(assistant_msg)
        if "tool" in action and action["tool"] in tools:
            func = tools[action["tool"]]
            result = func(**action["args"])
            return f"Answer: {result}"
    except json.JSONDecodeError:
        # If it’s not JSON, assume the model answered directly
        return f"Answer: {assistant_msg}"

# --- Run example ---
print(run_agent("What is the sum of 5 and 10?"))
print(run_agent("What is the product of 7 and 6?"))
