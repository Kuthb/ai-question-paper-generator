# AI Question Paper Generator

## 🚀 Overview
An AI-powered **question paper generation system** built with FastAPI.  
It dynamically generates question papers by balancing **difficulty levels, topic coverage, and question quality**, reducing manual effort from hours to minutes.

---

## 📂 Project Structure
- `app/` → FastAPI application and API endpoints  
- `data/` → Knowledge base (`sample_questions.json`) with 50+ categorized questions  
- `tests/` → API tests for validation  

---

## ▶️ Setup & Run Locally
```bash
# Clone repository and install dependencies
pip install -r requirements.txt  

# Start FastAPI server
uvicorn app.main:app --reload
