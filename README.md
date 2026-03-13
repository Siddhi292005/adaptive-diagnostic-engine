# Adaptive Diagnostic Engine

This project implements an adaptive quiz system that dynamically adjusts question difficulty based on a learner’s performance. The system evaluates answers, updates a learner ability score, and identifies weak topics during the session.

## Features

- Adaptive question selection based on ability score
- Ability score updates after each answer
- Prevention of repeated questions
- Weak topic detection
- Session-based quiz flow
- REST API built with FastAPI
- MongoDB database for storing questions and sessions

## Tech Stack

- Python
- FastAPI
- MongoDB
- PyMongo
- Uvicorn

## Project Structure

Internassignment
|->app
|    |->adaptive_engine.py
|   |->database.py
|   |->main.py
|   |->models.py
|   |->routes.py
|->seedq.py
|->.env


## API Endpoints

### Start Session

POST /start-session

Creates a new diagnostic session.

### Get Next Question

GET /next-question/{session_id}

Returns the next question based on the user's ability score.

### Submit Answer

POST /submit-answer

Evaluates the answer and updates the ability score.

### Result

GET /result/{session_id}

Returns ability score and weak topics identified during the test.

## Adaptive Algorithm

The system uses a probability-based ability update inspired by Item Response Theory (IRT):

P(correct) = 1 / (1 + exp(-(ability - difficulty)))

The learner's ability score is updated based on whether the answer was correct.

## Running the Project

### Install dependencies

pip install fastapi uvicorn pymongo python-dotenv

### Seed the database

python seedq.py

### Run the server

uvicorn app.main:app --reload

### Access API docs

http://127.0.0.1:8000/docs

## Future Improvements

- Larger question bank
- Better ability estimation models
- AI-based study recommendations
- Frontend dashboard for students