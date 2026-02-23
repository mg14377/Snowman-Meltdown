import random
from ascii_art import STAGES

MAX_MISTAKES = len(STAGES) - 1  # maximale Fehler = Anzahl der ASCII-Stufen minus 1

WORDS = ["python", "git", "github", "snowman", "meltdown"]

def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def display_game_state(mistakes, secret_word, guessed_letters):
    """Displays the current state of the game including ASCII-Art and guessed letters."""

    print("\n" + "-" * 20 + "\n")  # Trennlinie oben

    print(STAGES[mistakes])

    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word:", display_word.strip())

    print("\n" + "-" * 20 + "\n")  # Trennlinie unten

def play_game():
    secret_word = get_random_word()
    print("Welcome to Snowman Meltdown!\n")

    mistakes = 0
    guessed_letters = []

    while True:
        # Anzeige des aktuellen Spielzustands
        display_game_state(mistakes, secret_word, guessed_letters)

        # Eingabe mit Validierung
        while True:
            guess = input("Guess a letter: ").lower()

            if len(guess) != 1 or not guess.isalpha():
                print("Please enter a single alphabetical letter.")
                continue

            if guess in guessed_letters:
                print("You already guessed that letter!")
                continue

            # gültige Eingabe
            break

        guessed_letters.append(guess)

        if guess not in secret_word:
            mistakes += 1

        # Gewinn prüfen
        if all(letter in guessed_letters for letter in secret_word):
            display_game_state(mistakes, secret_word, guessed_letters)
            print("\nCongratulations! You saved the snowman!\n")
            break

        # Verlust prüfen
        if mistakes >= MAX_MISTAKES:
            display_game_state(mistakes, secret_word, guessed_letters)
            print("\nOh no! The snowman has melted!")
            print("The word was:", secret_word, "\n")
            break

    # Zeige die erste Phase der ASCII-Art und das Wort
    display_game_state(mistakes, secret_word, guessed_letters)

