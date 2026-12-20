import json
import re

from services.ai_service import generate_response


def start_interview(role, experience, difficulty, interview_type, total_questions):

    prompt = f"""
    You are an expert professional interviewer.

    Generate an interview for the following candidate:

    Role: {role}
    Experience: {experience}
    Difficulty: {difficulty}
    Interview Type: {interview_type}
    Number of Questions: {total_questions}

    Requirements:

    1. Generate exactly {total_questions} questions.
    2. Questions must be relevant to the selected role.
    3. Questions must match the selected experience and difficulty.
    4. Avoid duplicate or repetitive questions.
    5. Questions should sound like real interview questions.
    6. Include expected answer concepts for every question.
    7. Ask the Questions from Point of View of an Interviewer 

    Return ONLY valid JSON in this format:

    {{
        "role": "{role}",
        "experience": "{experience}",
        "difficulty": "{difficulty}",
        "interview_type": "{interview_type}",
        "questions": [
            {{
                "question_number": 1,
                "question": "Actual interview question",
                "topic": "Relevant topic",
                "expected_concepts": [
                    "Concept 1",
                    "Concept 2"
                ]
            }}
        ]
    }}
    """

    response = generate_response(prompt)

    try:
        match = re.search(r"\{.*\}", response, re.DOTALL)

        if not match:
            raise ValueError("AI did not return valid JSON")

        interview = json.loads(match.group())

        questions = interview.get("questions")

        if not isinstance(questions, list):
            raise ValueError("Invalid questions format")

        if len(questions) != total_questions:
            raise ValueError("Incorrect number of questions generated")

        for index, question in enumerate(questions, start=1):
            if not isinstance(question, dict):
                raise ValueError("Invalid question format")

            if not all(
                question.get(field)
                for field in ("question", "topic", "expected_concepts")
            ):
                raise ValueError("Incomplete question generated")

            question["question_number"] = index

        return interview

    except (json.JSONDecodeError, ValueError) as error:
        raise ValueError(f"Interview generation failed: {error}")
