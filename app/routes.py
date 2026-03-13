from fastapi import APIRouter
from app.database import questions_collection, sessions_collection
from app.adaptive_engine import abilityupdate
from bson import ObjectId
import random

router = APIRouter()

@router.post("/start-session")
def start_session():
    session={
        "ability_score":0.5,
        "questions_answered":0,
        "asked_questions":[],
        "weak_topics":[],
        "completed":False
    }

    result= sessions_collection.insert_one(session)

    return {"session_id":str(result.inserted_id)}

@router.get("/next-question/{session_id}")
def next_question(session_id: str):

    session = sessions_collection.find_one({"_id": ObjectId(session_id)})

    # stop test after 10 questions
    if session["questions_answered"] >= 10:
        return {
            "message": "Test completed",
            "weak_topics": session.get("weak_topics", [])
        }

    ability = session["ability_score"]

    # avoid repeated questions
    asked = [ObjectId(q) for q in session.get("asked_questions", [])]

    question = questions_collection.find_one(
        {
            "difficulty": {"$gte": ability - 0.1, "$lte": ability + 0.1},
            "_id": {"$nin": asked}
        }
    )

    # fallback if no difficulty match
    if not question:
        question = questions_collection.find_one(
            {"_id": {"$nin": asked}}
        )

    if not question:
        return {"message": "No more questions available"}

    question["_id"] = str(question["_id"])

    return question

@router.post("/submit-answer")
def submit_answer(session_id: str, question_id: str, answer: str):

    question = questions_collection.find_one({"_id": ObjectId(question_id)})

    correct = answer == question["correct_answer"]

    session = sessions_collection.find_one({"_id": ObjectId(session_id)})

    new_ability = abilityupdate(
        session["ability_score"],
        question["difficulty"],
        correct
    )

    update_data = {
        "$set": {"ability_score": new_ability},
        "$inc": {"questions_answered": 1},
        "$push": {"asked_questions": question_id}
    }

    # add weak topic if wrong
    if not correct:
        sessions_collection.update_one(
            {"_id": ObjectId(session_id)},
            {
                "$set": {"ability_score": new_ability},
                "$inc": {"questions_answered": 1},
                "$push": {
                    "asked_questions": question_id,
                    "weak_topics": question["topic"]
                }
            }
        )
    else:
        sessions_collection.update_one(
            {"_id": ObjectId(session_id)},
            update_data
        )

    return {
        "correct": correct,
        "new_ability": new_ability
    }

@router.get("/result/{session_id}")
def get_result(session_id: str):

    session = sessions_collection.find_one({"_id": ObjectId(session_id)})

    weak = list(set(session.get("weak_topics", [])))

    return {
        "ability_score": session["ability_score"],
        "weak_topics": weak,
        "recommendation": f"Focus on practicing {', '.join(weak)} topics."
    }