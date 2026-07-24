def run_quiz():
    print("Welcome to the Quiz!")
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
            "answer": "C"
        },
        {
            "question": "What is 2 + 2?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "B"
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
            "answer": "D"
        }
    ]
    score = 0

    for index, q in enumerate(questions):
            print(f"\nQuestion {index + 1}: {q['question']}")
            for option in q['options']:
                print(option)

            user_answer = input("Your answer (A/B/C/D): ").strip().upper()
            if user_answer == q['answer']:
                print("Correct!")
                score += 1
            else:
                print(f"Wrong! The correct answer was {q['answer']}.")

    print(f"\nQuiz completed! Your score: {score}/{len(questions)}")

run_quiz()

  
