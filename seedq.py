from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["adaptive_test"]

questions = [

{
"question":"Solve: 5x - 10 = 15",
"options":["3","4","5","6"],
"correct_answer":"5",
"difficulty":0.5,
"topic":"Algebra",
"tags":["linear"]
},

{
"question":"Antonym of 'expand'?",
"options":["grow","spread","shrink","increase"],
"correct_answer":"shrink",
"difficulty":0.4,
"topic":"Vocabulary",
"tags":["antonym"]
}

]

db.questions.insert_many(questions)
print("Seeded questions")