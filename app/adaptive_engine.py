def update_ability(current_ability, difficulty, correct):
    
    learning_rate = 0.1

    if correct:
        new_ability = current_ability + learning_rate * (1 - difficulty)
    else:
        new_ability = current_ability - learning_rate * difficulty

    new_ability = max(0.1, min(1.0, new_ability))

    return new_ability



from app.database import db

def get_next_question(ability):

    question = db.questions.find_one(
        {"difficulty": {"$gte": ability - 0.1, "$lte": ability + 0.1}}
    )

    return question