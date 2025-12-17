# tutor.py
# Intelligent tutoring logic (feedback and guidance)

def give_feedback(shape, user_answer, correct_answer):
    user_answer = float(user_answer)

    if abs(user_answer - correct_answer) < 0.0001:
        return "✅ Correct! Well done."

    difference = abs(user_answer - correct_answer)

    if difference < 5:
        return "Almost correct! Check your multiplication again."

    return "❌ Incorrect. Try reviewing the formula for " + shape
