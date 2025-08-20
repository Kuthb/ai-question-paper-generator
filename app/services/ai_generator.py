import random

def ai_generate_question(base_question: str, difficulty: str):
    """
    Dummy AI generator that modifies question slightly.
    In real case: integrate OpenAI / HuggingFace here.
    """
    variations = [
        f"{base_question} (Explain in detail)",
        f"{base_question} (Multiple choice)",
        f"{base_question} (Short answer)"
    ]
    return random.choice(variations)
