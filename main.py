import assets.database as database
from assets.functions import start_quiz, repeat_deleter

used_questions = {
    category: []
    for category in database.questions
}

used_count = {
    category: 0
    for category in database.questions
}

while True:
    print("==== which type of subjects do you want to choose? ====")
    print()

    cat_list = []

    for cat in database.questions:
        cat_list.append(cat)
        print(cat, end="   ")

    print("\n0. exit")

    category = input("please enter the category name: ")


    if category == "0":
        print("Exited")
        break
    category = category.capitalize().strip()

    if category in cat_list:

        result = repeat_deleter(category=category, database=database.questions, used=used_questions[category],count=used_count[category])

        updated_questions = result["updated_questions"]
        used_count[category] = result["used_count"]

        quiz_result = start_quiz(
            category=category,
            database=updated_questions
        )

        score = quiz_result["score"]
        first_hand_used_questions = quiz_result["used_questions"]

        used_questions[category].extend(first_hand_used_questions)
        used_count[category] += len(first_hand_used_questions)

        print("----> Your score:", score, "<----")
        print()

    else:
        print("Wrong option selected")
