import requests
import json
import html
import random

class Question:
    def __init__(self, text, correct_answer, incorrect_answers):
        self.text = html.unescape(text)
        self.correct_answer = html.unescape(correct_answer)
        self.incorrect_answers = [html.unescape(ans) for ans in incorrect_answers]
        self.all_answers = incorrect_answers + [correct_answer]
        random.shuffle(self.all_answers)

    def display(self):
        print(f"\nQuestion: {self.text}")
        for i, answer in enumerate(self.all_answers, 1):
            print(f"  {i}. {html.unescape(answer)}")

    def check_answer(self, user_choice):
        try:
            selected = self.all_answers[user_choice - 1]
            return selected == self.correct_answer
        except:
            return False


class Quiz:
    def __init__(self):
        self.questions = []
        self.score = 0

    def fetch_questions(self, amount=10):
        url = f"https://opentdb.com/api.php?amount={amount}"
        response = requests.get(url)

        if response.status_code != 200:
            print("Error: Could not fetch questions from API.")
            return False

        data = response.json()

        if data["response_code"] != 0:
            print("API returned an error.")
            return False

        for item in data["results"]:
            q = Question(
                text=item["question"],
                correct_answer=item["correct_answer"],
                incorrect_answers=item["incorrect_answers"]
            )
            self.questions.append(q)
        return True

    def reset_quiz(self):
        """Clears old data and restarts the quiz fresh."""
        self.questions = []
        self.score = 0
        print("\n🔄 Resetting quiz...\n")
        self.start_quiz()

    def start_quiz(self):
        print("Welcome to the Trivia Quiz!")
        print("Fetching 10 questions from Open Trivia Database...\n")

        if not self.fetch_questions(10):
            print("Failed to load questions. Exiting.")
            return

        self.score = 0

        for i, question in enumerate(self.questions, 1):
            print(f"Question {i}/10")
            question.display()

            while True:
                try:
                    choice = int(input("\nYour answer (1-4): "))
                    if 1 <= choice <= 4:
                        break
                    else:
                        print("Please enter a number between 1 and 4.")
                except ValueError:
                    print("Invalid input. Enter a number.")

            if question.check_answer(choice):
                print("Correct! ✅")
                self.score += 1
            else:
                print(f"Wrong! ❌ The correct answer was: {question.correct_answer}")

        print("\n" + "=" * 40)
        print(f"QUIZ COMPLETE! Your score: {self.score}/10")
        percentage = (self.score / 10) * 100
        print(f"That's {percentage:.1f}%")
        print("=" * 40)

        again = input("\nDo you want to play again? (y/n): ").lower()
        if again == "y":
            self.reset_quiz()
        else:
            print("Thanks for playing! 😊")


if __name__ == "__main__":
    quiz = Quiz()
    quiz.start_quiz()
