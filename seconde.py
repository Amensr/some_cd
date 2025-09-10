import random

print("Welcome to Hangman!")

words = ["hacker", "bounty", "random"]
secret_word = random.choice(words)

guessed_letters = set()
attempts = 6

while attempts > 0:
    display_word = ''.join([letter if letter in guessed_letters else '_' for letter in secret_word])
    print(f"\nWord: {display_word}")
    print(f"Attempts left: {attempts}")

    guess = input("Guess a letter: ").lower()
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.add(guess)

    if guess in secret_word:
        print("Right!")
        if all(letter in guessed_letters for letter in secret_word):
            print(f"Congratulations! You guessed the word: {secret_word}")
            break
    else:
        print("Wrong!")
        attempts -= 1

if attempts == 0:
    print(f"Sorry, you're out of attempts. The word was: {secret_word}")

print("Thanks for playing!")