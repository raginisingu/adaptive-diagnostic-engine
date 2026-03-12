from app.adaptive_engine import get_next_question

ability = 0.5

question = get_next_question(ability)

print(question["question"])