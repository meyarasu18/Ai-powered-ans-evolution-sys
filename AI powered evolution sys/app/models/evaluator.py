from services.similarity import (
    calculate_similarity
)

from services.grading import (
    calculate_grade
)

from services.feedback import (
    generate_feedback
)

class AnswerEvaluator:

    def evaluate(
        self,
        model_answer,
        student_answer
    ):

        similarity = calculate_similarity(
            model_answer,
            student_answer
        )

        score = calculate_grade(
            similarity
        )

        feedback = generate_feedback(
            score
        )

        return {
            "similarity": similarity,
            "score": score,
            "feedback": feedback
        }