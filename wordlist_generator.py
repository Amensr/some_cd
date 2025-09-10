
import itertools

# Liste de caractères de base
characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"

# Longueur des mots de passe à générer
length = 8

# Générer toutes les combinaisons possibles
combinations = itertools.product(characters, repeat=length)

# Écrire les combinaisons dans un fichier
with open("wordlist.txt", "w") as file:
    for combination in combinations:
        file.write("".join(combination) + "\n")