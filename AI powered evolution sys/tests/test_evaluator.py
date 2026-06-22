import unittest

from app.models.evaluator import AnswerEvaluator


class TestAnswerEvaluator(unittest.TestCase):

    def setUp(self):
        self.evaluator = AnswerEvaluator()

    def test_evaluation(self):

        model_answer = (
            "Artificial Intelligence is the "
            "simulation of human intelligence "
            "by machines."
        )

        student_answer = (
            "AI enables machines to think "
            "and make decisions like humans."
        )

        result = self.evaluator.evaluate(
            model_answer,
            student_answer
        )

        self.assertIn(
            "similarity",
            result
        )

        self.assertIn(
            "score",
            result
        )

        self.assertIn(
            "feedback",
            result
        )

        self.assertGreaterEqual(
            result["score"],
            0
        )

        self.assertLessEqual(
            result["score"],
            10
        )


if __name__ == "__main__":
    unittest.main()