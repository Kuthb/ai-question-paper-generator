import json, random
from app.services.ai_generator import ai_generate_question

with open("data/sample_questions.json", "r", encoding="utf-8") as f:
    kb = json.load(f)

def generate_paper(subject: str, difficulty: str, num_questions: int):
    subject_data = next((item for item in kb if item["subject"].lower() == subject.lower()), None)
    if not subject_data:
        return {"error": f"Subject '{subject}' not found"}

    # Extract difficulty-specific questions
    difficulty_data = subject_data.get("questions", {}).get(difficulty.capitalize(), [])
    if not difficulty_data:
        return {"error": f"No questions available for {subject} with difficulty {difficulty}"}

    # Randomly sample from the list
    selected = random.sample(difficulty_data, min(num_questions, len(difficulty_data)))

    generated = []
    for q in selected:
        try:
            text = q.get("text") or q.get("question")
            if not text:
                continue
            generated.append(ai_generate_question(text, difficulty))
        except Exception as e:
            generated.append({"error": str(e), "original": q})

    return {"subject": subject, "difficulty": difficulty, "questions": generated}
