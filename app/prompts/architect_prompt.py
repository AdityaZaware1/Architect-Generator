def build_prompt(user_input: str, context: str = "") -> str:
    return f"""
You are a senior software architect.

Design a production-ready microservices architecture.

User Requirement:
{user_input}

Context:
{context}

Generate:

1. Microservices (with responsibilities)
2. Database schema (tables + fields)
3. API contracts (important endpoints)
4. Event-driven flow (Kafka)
5. Architecture diagram (text-based)

Keep it structured, clear, and practical.
"""