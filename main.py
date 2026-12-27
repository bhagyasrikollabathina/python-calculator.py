
import random
import string
from collections import Counter


# Number Guessing Game
def play_game():
    secret_number = random.randint(1, 100)
    attempts = 7
    score = 100
    guesses = 0

    print("\n--- NUMBER GUESSING GAME ---")
    print("Guess a number between 1 and 100.")
    print("You have 7 attempts.")

    while guesses < attempts:
        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100.")
                continue

        except ValueError:
            print("Invalid input! Enter a whole number.")
            continue

        guesses += 1

        if guess == secret_number:
            print("Congratulations! Correct guess!")
            score = max(0, 100 - (guesses - 1) * 10)
            print("Attempts used:", guesses)
            print("Your score:", score)
            return score

        elif guess < secret_number:
            print("Too low! Try again.")

        else:
            print("Too high! Try again.")

    print("\nGame Over!")
    print("The secret number was:", secret_number)
    print("Attempts used:", guesses)
    print("Your score: 0")
    return 0


# Word Counter
def count_words(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", filename)
        return

    # Remove punctuation
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()
    word_counts = Counter(words)

    print("\n--- WORD COUNT RESULTS ---")
    print("Total words:", len(words))
    print("Unique words:", len(word_counts))

    print("\nTop 10 Most Common Words")
    print("------------------------")

    for word, count in word_counts.most_common(10):
        print(f"{word:<15} {count:>5}")


# Main Menu
def main():
    best_score = 0

    while True:
        print("\n==============================")
        print(" NUMBER GUESSING & WORD COUNTER")
        print("==============================")
        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Quit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            score = play_game()

            if score > best_score:
                best_score = score

            print("Best score:", best_score)

        elif choice == "2":
            filename = input("Enter text filename: ").strip()
            count_words(filename)

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Select 1, 2 or 3.")


# Start program
if __name__ == "__main__":
    main()
