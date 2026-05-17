from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI(title="Digital Addiction Monitor Bot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str
    screen_time_hours: float = 0
    unlock_count: int = 0
    social_media_hours: float = 0
    sleep_hours: float = 8
    age_group: str = "adult"

class ChatResponse(BaseModel):
    reply: str
    risk_level: str
    score: int
    recommendations: List[str]
    metrics: Dict[str, float]


def calculate_addiction_score(screen_time_hours: float, unlock_count: int, social_media_hours: float, sleep_hours: float):
    score = 0

    if screen_time_hours <= 2:
        score += 10
    elif screen_time_hours <= 4:
        score += 25
    elif screen_time_hours <= 6:
        score += 45
    elif screen_time_hours <= 8:
        score += 65
    else:
        score += 85

    if unlock_count <= 30:
        score += 5
    elif unlock_count <= 60:
        score += 15
    elif unlock_count <= 100:
        score += 25
    elif unlock_count <= 150:
        score += 35
    else:
        score += 45

    if social_media_hours <= 1:
        score += 5
    elif social_media_hours <= 2:
        score += 15
    elif social_media_hours <= 4:
        score += 30
    elif social_media_hours <= 6:
        score += 40
    else:
        score += 50

    if sleep_hours >= 8:
        score -= 10
    elif sleep_hours >= 7:
        score -= 5
    elif sleep_hours >= 6:
        score += 5
    else:
        score += 20

    final_score = max(0, min(100, int(score / 2)))
    return final_score


def get_risk_level(score: int):
    if score < 25:
        return "Low"
    if score < 50:
        return "Moderate"
    if score < 75:
        return "High"
    return "Severe"


def generate_recommendations(score: int, screen_time_hours: float, unlock_count: int, social_media_hours: float, sleep_hours: float):
    recommendations = []

    if screen_time_hours > 6:
        recommendations.append("Set daily app limits and reduce total screen time by 1 to 2 hours this week.")
    if unlock_count > 100:
        recommendations.append("Turn off non essential notifications to reduce frequent phone checking.")
    if social_media_hours > 3:
        recommendations.append("Schedule fixed social media windows instead of continuous scrolling.")
    if sleep_hours < 7:
        recommendations.append("Avoid screens at least 1 hour before sleep to improve rest quality.")

    if score >= 75:
        recommendations.append("Try a 24 hour digital detox on one weekend day.")
        recommendations.append("Replace one online habit with an offline activity like walking, reading, or exercise.")
    elif score >= 50:
        recommendations.append("Use focus mode during study or work sessions.")
        recommendations.append("Keep your phone out of reach during meals and before bed.")
    elif score >= 25:
        recommendations.append("Track your daily usage and identify the top distracting apps.")
    else:
        recommendations.append("Your digital habits look balanced. Keep maintaining healthy boundaries.")

    return recommendations


def build_reply(message: str, risk_level: str, score: int, recommendations: List[str]):
    base = "I analyzed your digital usage pattern. "
    insight = "Your current digital addiction risk is {} with a score of {} out of 100. ".format(risk_level, score)

    if "help" in message.lower() or "improve" in message.lower() or "reduce" in message.lower():
        action = "Here are the best ways to improve your habits: " + " ".join(recommendations)
    elif "score" in message.lower() or "risk" in message.lower():
        action = "This score is based on screen time, phone unlock frequency, social media use, and sleep quality."
    else:
        action = "Based on your inputs, I recommend the following: " + " ".join(recommendations)

    return base + insight + action


@app.get("/")
def read_root():
    return {"message": "Digital Addiction Monitor Bot API is running"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    score = calculate_addiction_score(
        request.screen_time_hours,
        request.unlock_count,
        request.social_media_hours,
        request.sleep_hours,
    )
    risk_level = get_risk_level(score)
    recommendations = generate_recommendations(
        score,
        request.screen_time_hours,
        request.unlock_count,
        request.social_media_hours,
        request.sleep_hours,
    )
    reply = build_reply(request.message, risk_level, score, recommendations)

    return ChatResponse(
        reply=reply,
        risk_level=risk_level,
        score=score,
        recommendations=recommendations,
        metrics={
            "screen_time_hours": request.screen_time_hours,
            "unlock_count": request.unlock_count,
            "social_media_hours": request.social_media_hours,
            "sleep_hours": request.sleep_hours,
        },
    )
