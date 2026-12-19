"""TechVastra - AI-enabled tailor & customer service platform (core demo).

Core idea: customers book appointments, tailors are recommended by
specialisation, rating, availability and workload, and a simple chatbot
answers common questions. Demo data is in memory; production uses MySQL.
"""
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="TechVastra Platform")

TAILORS = [
    {"id": 1, "name": "Anitha", "specialisation": "blouse", "rating": 4.8, "available": True, "workload": 2},
    {"id": 2, "name": "Ravi", "specialisation": "shirt", "rating": 4.6, "available": True, "workload": 5},
    {"id": 3, "name": "Meena", "specialisation": "blouse", "rating": 4.9, "available": False, "workload": 1},
    {"id": 4, "name": "Kiran", "specialisation": "dress", "rating": 4.7, "available": True, "workload": 3},
]

APPOINTMENTS = []


class Appointment(BaseModel):
    customer: str
    tailor_id: int
    service: str
    date: str


@app.get("/health")
def health():
    return {"status": "ok", "service": "techvastra"}


@app.get("/tailors/recommend")
def recommend_tailor(specialisation: str):
    """Recommend available tailors: best rating first, lower workload first."""
    matches = [
        t for t in TAILORS
        if t["specialisation"] == specialisation.lower() and t["available"]
    ]
    matches.sort(key=lambda t: (-t["rating"], t["workload"]))
    return {"specialisation": specialisation, "recommended": matches}


@app.post("/appointments")
def book_appointment(appointment: Appointment):
    tailor = next((t for t in TAILORS if t["id"] == appointment.tailor_id), None)
    if tailor is None or not tailor["available"]:
        return {"status": "rejected", "reason": "Tailor not available"}
    record = appointment.model_dump()
    record["tailor_name"] = tailor["name"]
    record["status"] = "confirmed"
    APPOINTMENTS.append(record)
    return record


@app.get("/chat")
def chatbot(question: str):
    """Simple rule-based chatbot. Replace with NLP/LLM in production."""
    text = question.lower()
    if "price" in text or "cost" in text:
        return {"reply": "Stitching prices depend on the garment. Please book an appointment for an exact quote."}
    if "time" in text or "days" in text or "delivery" in text:
        return {"reply": "Normal delivery takes 4-7 days. Urgent orders can be discussed with the tailor."}
    if "book" in text or "appointment" in text:
        return {"reply": "You can book an appointment from the appointments section."}
    return {"reply": "Thanks for your message. Our team will reply shortly."}
