def generate_response(question, documents, reasoning_facts):
    context = "\n\n".join(doc["content"] for doc in documents)

    response = f"""
Question:
{question}

Relevant Movie Knowledge:
{context}

Logical Facts:
{reasoning_facts}

Answer:
Based on the movies above, here is a helpful response.
"""
    return response.strip()
