from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from app.database import db
from app.adaptive_engine import get_next_question
from app.ai_insights import generate_study_plan

app = FastAPI()

# Redirect root URL to API docs
@app.get("/")
def home():
    return RedirectResponse(url="/docs")

@app.get("/next-question")
def next_question(ability: float = 0.5):

    question = get_next_question(ability)

    return {
        "question": question["question"],
        "options": question["options"],
        "difficulty": question["difficulty"]
    }

@app.get("/study-plan")
def study_plan():

    performance = {
        "correct_answers": 6,
        "incorrect_answers": 4,
        "weak_topics": ["Algebra", "Percentages"]
    }

    plan = generate_study_plan(performance)

    return {"study_plan": plan}