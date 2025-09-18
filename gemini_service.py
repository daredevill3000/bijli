import google.generativeai as genai
import os
import random

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")

# Generate MCQ questions
def generate_questions(role, skills_text):
    questions = []
    for i in range(5):
        question = f"What is key skill #{i+1} for {role}?"
        correct = f"Skill {i+1}"
        options = [correct] + [f"Option {i+2}", f"Option {i+3}", f"Option {i+4}"]
        random.shuffle(options)
        questions.append({
            "question": question,
            "options": options,
            "answer": correct
        })
    return questions

# Evaluate answers
def evaluate_answers(user_answers, questions):
    feedback = []
    score = 0
    for i, q in enumerate(questions):
        selected = user_answers.get(str(i))
        correct = q["answer"]
        if selected == correct:
            feedback.append({"question": q["question"], "correct": True})
            score += 1
        else:
            feedback.append({"question": q["question"], "correct": False, "correct_answer": correct})
    feedback.append({"total_score": score, "advice": "Focus on improving the incorrect skills."})
    return feedback
