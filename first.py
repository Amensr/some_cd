#fname = str(input("Enter your first name:\n "))
#lname = str(input("Enter your last name:\n "))
#old = int(input("How old are you ?\n"))
#print(f"Hello my name is {fname} {lname} and my username is {fname.lower()}.{lname.lower()}@example.com")
#print(f"Hello my username is @cyber{fname} and I am a cyber security student. I have {old} years old.")

import random

print("Welcome to Hangman!")

words = ["hacker", "bounty", "randoms"]
display_word = []
secret_word = random.choice(words)
for letter in secret_word:
    display_word += '_'
print(f"The secret word is: {display_word}")
guess = input("Guess a letter: ").lower()
print(f"{guess}")
#if guess in secret_word:
 #   print("Right")
#else:
 #   print("Wrong")
for lettre in secret_word:
    if lettre == guess:
        print("Right")
    else:
        print("Wrong")
# print(f"The secret word is: {secret_word}")
print("Thanks for playing!") 