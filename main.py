
import requests
import random
import html



def main():
    """Run the complete Trivia Challenge game."""

    print("=" * 40)
    print("       TRIVIA CHALLENGE")
    print("=" * 40)

    print("Retrieving trivia questions...")

    questions = get_questions()

    if questions is None:
        print("Program ended.")
        return

    print(f"{len(questions)} questions successfully retrieved!")

    score = 0

    for number, question in enumerate(questions, start=1):
        score = ask_question(question, number, score)

    display_results(score, len(questions))





def get_questions():
    """Retrieve five random trivia questions from the Open Trivia Database."""

    url = "https://opentdb.com/api.php?amount=5"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()

        if data["response_code"] == 0:
            return data["results"]

        elif data["response_code"] == 5:
            print("Error: Too many requests. Please wait.")

        elif data["response_code"] == 1:
            print("Error: Not enough questions available.")

        else:
            print("Error: The trivia API returned an unsuccessful response.")

    except requests.exceptions.RequestException:
        print("Error: Unable to connect to the trivia API.")
        print("Please check your internet connection.")

    except ValueError:
        print("Error: Unable to read the API response.")

    return None


def prepare_answers(question):
    """Combine, decode, and randomize the possible answers."""

    correct_answer = html.unescape(question["correct_answer"])

    answers = [correct_answer]

    for answer in question["incorrect_answers"]:
        answers.append(html.unescape(answer))

    random.shuffle(answers)

    return answers, correct_answer


def get_user_answer():
    """Ask the player for an answer and validate their input."""

    while True:
        answer = input("\nEnter your answer (1-4): ")

        if not answer.isdigit():
            print("Invalid input. Please enter a number from 1 to 4.")
        elif int(answer) < 1 or int(answer) > 4:
            print("Invalid selection. Please enter a number from 1 to 4.")
        else:
            return int(answer)



def ask_question(question, question_number, score):
    """Display a question, check the answer, and update the score."""

    answers, correct_answer = prepare_answers(question)

    print(f"\nQuestion {question_number} of 5")
    print(f"Category: {html.unescape(question['category'])}")
    print(f"Difficulty: {question['difficulty']}")
    print(f"\n{html.unescape(question['question'])}")

    for number, answer in enumerate(answers, start=1):
        print(f"{number}. {answer}")

    user_answer = get_user_answer()

    if answers[user_answer - 1] == correct_answer:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")
        print(f"The correct answer was: {correct_answer}")

    print(f"Current Score: {score}/{question_number}")

    return score



def display_results(score, total_questions):
    """Calculate and display the player's final results."""

    incorrect = total_questions - score
    percentage = (score / total_questions) * 100

    print("\n" + "=" * 40)
    print("          FINAL RESULTS")
    print("=" * 40)

    print(f"Total Questions: {total_questions}")
    print(f"Correct Answers: {score}")
    print(f"Incorrect Answers: {incorrect}")
    print(f"Percentage Score: {percentage:.1f}%")

    print("\nThank you for playing Trivia Challenge!")
    print("=" * 40)



if __name__ == "__main__":
    main()