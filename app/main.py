from fastapi import FastAPI
from app.routes import generate, knowledge_base

app = FastAPI(title="AI Question Paper Generator")

# Register routes
app.include_router(generate.router, prefix="/generate", tags=["Generate"])
app.include_router(knowledge_base.router, prefix="/kb", tags=["Knowledge Base"])

@app.get("/")
def root():
    return {"message": "AI Question Paper Generator is running 🚀"}
