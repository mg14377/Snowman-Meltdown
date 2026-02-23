import random
from ascii_art import STAGES

MAX_MISTAKES = len(STAGES) - 1  # maximale Fehler = Anzahl der ASCII-Stufen minus 1

WORDS = ["python", "git", "github", "snowman", "meltdown"]

def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]

def display_game_state(mistakes, secret_word, guessed_letters):
    """Displays the current state of the game including ASCII-Art and guessed letters."""
    print(STAGES[mistakes])

    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    print("Word:", display_word.strip())

def play_game():
    secret_word = get_random_word()
    print("Welcome to Snowman Meltdown!")

    mistakes = 0
    guessed_letters = []

    while True:
        display_game_state(mistakes, secret_word, guessed_letters)

        guess = input("Guess a letter: ").lower()

        if guess in guessed_letters:
            print("You already guessed that letter!")
            continue

        guessed_letters.append(guess)

        if guess not in secret_word:
            mistakes += 1

        # Überprüfen, ob das Spiel vorbei ist
        if all(letter in guessed_letters for letter in secret_word):
            print("Congratulations! You saved the snowman!")
            break
        elif mistakes >= MAX_MISTAKES:
            print("Oh no! The snowman has melted!")
            print("The word was:", secret_word)
            break

    # Zeige die erste Phase der ASCII-Art und das Wort
    display_game_state(mistakes, secret_word, guessed_letters)

