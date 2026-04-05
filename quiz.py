import random
questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["A. Python", "B. Java", "C. JavaScript", "D. All of the above"],
        "answer": "D"
    },
    {
        "question": "Who developed Python?",
        "options": ["A. Elon Musk", "B. Guido van Rossum", "C. Bill Gates", "D. Mark Zuckerberg"],
        "answer": "B"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Process Unit", "B. Central Processing Unit", "C. Computer Personal Unit", "D. Control Processing Unit"],
        "answer": "B"
    },
    {
        "question": "Which data structure uses FIFO?",
        "options": ["A. Stack", "B. Queue", "C. Tree", "D. Graph"],
        "answer": "B"
    }
]

def run_quiz():
    score = 0
    total_questions = len(questions)
    random.shuffle(questions)

    print("\nWelcome to the Quiz Game!\n")

    for i, q in enumerate(questions, 1):
        print(f"Q{i}. {q['question']}")
        for option in q["options"]:
            print(option)

        user_answer = input("Your answer (A/B/C/D): ").strip().upper()

        if user_answer == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer: {q['answer']}\n")

    print("Quiz Completed!")
    print(f"Your Score: {score}/{total_questions}")

    percentage = (score / total_questions) * 100

    if percentage == 100:
        print("Perfect score! You're cracked.")
    elif percentage >= 70:
        print("Solid performance!")
    elif percentage >= 40:
        print("Decent, but you can do better.")
    else:
        print("Bro… we need to study.")

while True:
    run_quiz()
    
    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thanks for playing!")
        break