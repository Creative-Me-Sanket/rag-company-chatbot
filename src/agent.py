from ollama import chat

def decide_tool(question):
    prompt=f"""
Your are an AI Agent

Available Tools:

1. search_policy
    Use for company policy questions.

2. calculator
    Use for mathematical calculations

3. current_time
    use for questions about date or time.

return ONLY the tool name.

Question:
{question}
"""

    response = chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"].strip()