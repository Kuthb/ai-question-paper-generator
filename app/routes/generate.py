from fastapi import APIRouter
from app.services.paper_generator import generate_paper
from app.services.cache_manager import cache

router = APIRouter()

@router.get("/paper")
def generate_question_paper(subject: str, difficulty: str = "medium", num_questions: int = 10):
    key = f"{subject}-{difficulty}-{num_questions}"
    if key in cache:
        return {"cached": True, "paper": cache[key]}
    
    paper = generate_paper(subject, difficulty, num_questions)
    cache[key] = paper
    return {"cached": False, "paper": paper}
