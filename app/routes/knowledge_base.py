from fastapi import APIRouter
import json

router = APIRouter()

with open("data/sample_questions.json", "r", encoding="utf-8") as f:
    kb = json.load(f)

@router.get("/")
def get_kb():
    return {"knowledge_base": kb}

@router.get("/count")
def kb_count():
    total_qs = sum(len(item["questions"]) for item in kb)
    return {"topics": len(kb), "total_questions": total_qs}
