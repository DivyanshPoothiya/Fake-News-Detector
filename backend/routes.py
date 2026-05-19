import json

from fastapi import APIRouter

from news_detector.config import METRICS_PATH
from news_detector.explanation import get_llm_explanation
from news_detector.prediction import predict_text
from news_detector.verification import verify_with_web

from .models import NewsRequest

# DATABASE IMPORT
from database import conn, cursor


router = APIRouter()


@router.get("/")
def root():
    return {"message": "Fake News Detection API is running!"}


@router.get("/metrics")
def metrics():

    if not METRICS_PATH.exists():
        return {"message": "Train the model to generate metrics.json"}

    with METRICS_PATH.open("r", encoding="utf-8") as metrics_file:
        return json.load(metrics_file)


@router.post("/predict")
def predict(data: NewsRequest):

    # ML Prediction
    result = predict_text(data.text)

    # SAVE TO DATABASE
    cursor.execute(
        "INSERT INTO history (news, prediction) VALUES (?, ?)",
        (data.text, result.label)
    )

    conn.commit()

    # Web verification
    verification = verify_with_web(data.text)

    # LLM explanation
    explanation = get_llm_explanation(data.text, result)

    return {
        "label": result.label,
        "prediction": result.prediction,
        "confidence": result.confidence,
        "model_label": result.model_label,
        "model_confidence": result.model_confidence,
        "vocabulary_coverage": result.vocabulary_coverage,
        "word_count": result.word_count,
        "risk_flags": result.risk_flags,
        "web_verification": verification.to_dict(),
        "explanation": explanation,
    }


@router.get("/history")
def history():

    cursor.execute("SELECT * FROM history")

    rows = cursor.fetchall()

    result = []

    for row in rows:
        result.append({
            "id": row[0],
            "news": row[1],
            "prediction": row[2]
        })

    return result