import json

def load_kb():
    with open("data/sample_questions.json", "r", encoding="utf-8") as f:
        return json.load(f)
