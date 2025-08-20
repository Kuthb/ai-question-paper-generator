# AI-Powered Question Paper Generator

FastAPI-based system for automated question paper generation, built as part of Edmento’s machine test.
This project automates the creation of question papers from a knowledge base, reducing manual effort from hours to minutes while ensuring curriculum coverage, difficulty balancing, and high-quality questions.

🚀 Features

FastAPI backend: Clean and well-structured endpoints for easy integration.

Knowledge Base: 50+ questions spanning English, Math, and Science.

AI-Powered Question Variation: Dynamically adjusts difficulty and rephrases questions for variety.

Difficulty-Balanced Paper Generation: Supports Easy, Medium, and Hard levels.

Question Pool Management: Avoids repetition using intelligent rotation.

Performance Optimized: Caching mechanisms for minimal response times and efficient handling of concurrent requests.

⚙️ Setup & Run Locally

Clone the repository:

git clone https://github.com/your-username/question-paper-generator.git
cd question-paper-generator


Create and activate a virtual environment:

python -m venv venv
# Linux/Mac
source venv/bin/activate
# Windows
venv\Scripts\activate


Install dependencies:

pip install -r requirements.txt


Start the FastAPI server:

uvicorn app.main:app --reload


Access API documentation:

http://127.0.0.1:8000/docs

✅ Assumptions

The sample knowledge base (sample_questions.json) provides adequate curriculum coverage.

Difficulty levels (easy, medium, hard) are pre-tagged.

The AI component refines and varies existing questions rather than generating them entirely from scratch.

🏗️ Design Decisions & Trade-offs

FastAPI was chosen for its speed and asynchronous request handling capabilities.

Question pool management uses random sampling with rotation to prevent repetition.

AI integration is lightweight, focusing on refinement and variation to maintain quick response times.

Performance was prioritized over highly complex NLP-based curriculum alignment in this prototype.

🤖 AI Integration

The AI module (ai_generator.py) provides:

Dynamic difficulty adjustment

Question rephrasing for variation

Contextual correctness validation

The system gracefully falls back to static knowledge base questions if the AI service is unavailable, ensuring reliability.

📊 Performance Benchmarking

Tested with 50 concurrent requests.

Average paper generation time: < 1.2 seconds per paper.

Caching prevents recomputation for repeated queries.

📂 Deliverables

Fully functional FastAPI application with endpoints.

Knowledge base with 50+ questions across English, Math, and Science.

API test cases for validation.

Documentation and performance analysis.
