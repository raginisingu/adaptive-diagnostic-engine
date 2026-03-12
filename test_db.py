from app.database import db

count = db.questions.count_documents({})
print("Total questions:", count)

questions = db.questions.find()

for q in questions:
    if "question" in q:
        print(q["question"])