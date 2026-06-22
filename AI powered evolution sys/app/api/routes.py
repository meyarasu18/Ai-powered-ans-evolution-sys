from fastapi import APIRouter

from app.models.evaluator import (
    AnswerEvaluator
)

router = APIRouter()

@router.post("/evaluate")
def evaluate_answer(data: dict):

    evaluator = AnswerEvaluator()

    result = evaluator.evaluate(
        data["model_answer"],
        data["student_answer"]
    )

    return result