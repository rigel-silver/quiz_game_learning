import random

def start_quiz(category: str, database: dict):
    e_l_o_u_q = []
    score = 0

    selected_questions = random.sample(database[category], k=5)

    for que in selected_questions:

        print(que["question"])
        e_l_o_u_q.append(que["question"])

        i = 1
        for item in que["options"]:
            print(i, ":", item, end="  ")
            i += 1
        print()

        user_answer = int(input("Your answer: "))
        if user_answer - 1 == que["answer"]:
            score += 1

    return {
        "score": score,
        "used_questions": e_l_o_u_q
    }


def repeat_deleter(database: dict, category: str, used: list, count: int):

    questions = database[category]

    updated_questions = [
        que for que in questions
        if que["question"] not in used
    ]

    if count >= 15:
        count = 0
        updated_questions = questions.copy()
        used.clear()

    updated_database = database.copy()

    updated_database[category] = updated_questions

    return {
        "updated_questions": updated_database,
        "used_count": count
    }
