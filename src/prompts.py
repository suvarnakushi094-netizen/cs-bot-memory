def build_prompt(user_memory, current_question):

    history = ""

    for item in user_memory:
        history += f"Q: {item['question']}\n"
        history += f"A: {item['answer']}\n\n"

    prompt = f"""
You are a helpful customer support assistant.

Previous conversation:
{history}

Current user question:
{current_question}

Provide helpful answer.
"""

    return prompt