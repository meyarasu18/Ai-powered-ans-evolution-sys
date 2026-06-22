def calculate_grade(
        similarity_score):

    grade = round(
        similarity_score * 10,
        2
    )

    return grade