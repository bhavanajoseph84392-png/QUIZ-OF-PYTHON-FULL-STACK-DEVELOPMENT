# List of questions, options, and correct answers
questions = [
    {
        "question": "What is the capital of France?",
        "options": ["A. Paris", "B. London", "C. Berlin", "D. Madrid"],
        "answer": "A"
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["A. Earth", "B. Mars", "C. Venus", "D. Jupiter"],
        "answer": "B"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["A. William Shakespeare", "B. Charles Dickens", "C. J.K. Rowling", "D. Mark Twain"],
        "answer": "A"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["A. Atlantic Ocean", "B. Indian Ocean", "C. Arctic Ocean", "D. Pacific Ocean"],
        "answer": "D"
    },
    {
        "question": "What is the freezing point of water in Celsius?",
        "options": ["A. 0°C", "B. 100°C", "C. 32°C", "D. -1°C"],
        "answer": "A"
    }
]

# Function to ask questions and check answers
def ask_question(question_data):
    print(question_data["question"])
    for option in question_data["options"]:
        print(option)

    # Take the user's answer
    user_answer = input("Enter your answer (A/B/C/D): ").upper()

    # Check if the answer is correct
    if user_answer == question_data["answer"]:
        return 1  # Correct answer
    else:
        return 0  # Incorrect answer

# Main function to run the quiz
def quiz():
    score = 0
    print("Welcome to the Quiz!")
    
    # Loop through all the questions
    for q in questions:
        score += ask_question(q)

    # Display the final score
    print(f"\nYour final score is: {score}/{len(questions)}")
    
    if score == len(questions):
        print("Excellent! You got all the answers correct!")
    elif score >= len(questions) // 2:
        print("Good job! You scored more than half marks.")
    else:
        print("Better luck next time!")

# Run the quiz
quiz()