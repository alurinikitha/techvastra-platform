# TechVastra — AI-Enabled Tailor & Customer Service Platform

Digitises tailoring operations: customer appointments, tailor recommendation,
order handling and a customer-support chatbot in one system.

## Tech stack
Python · FastAPI · REST APIs · MySQL (production) · NLP chatbot · Git/GitHub

## Features in this core version
- `GET /tailors/recommend?specialisation=blouse` — recommends available tailors
  by rating and current workload
- `POST /appointments` — books an appointment with an available tailor
- `GET /chat?question=...` — answers common customer questions automatically

## Run it
```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
Open http://127.0.0.1:8000/docs to test every endpoint.

## Interview notes (prepare these)
- Recommendation logic: filter by specialisation + availability, sort by rating, then workload.
- Database design: customers, tailors, appointments, orders and measurements tables in MySQL.
- Chatbot: rule-based now; NLP/LLM can understand free-text questions in production.
- Real problem solved: tailoring shops manage everything on paper/WhatsApp; this brings it into one system.
