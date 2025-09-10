mapping = {
    "2": ["a", "b", "c", "à", "â", "ä", "æ", "ç"],
    "3": ["d", "e", "f", "é", "è", "ê", "ë"],
    "4": ["g", "h", "i", "î", "ï"],
    "5": ["j", "k", "l"],
    "6": ["m", "n", "o", "ô", "ö"],
    "7": ["p", "q", "r", "s", "ß"],
    "8": ["t", "u", "v", "ù", "ü", "û"],
    "9": ["w", "x", "y", "z", "ÿ"]
}

sequence = input("Entrez la séquence (ex: 222-33-555-555-7-44-666-66-33): ")
groups = sequence.split('-')
result = ""

for group in groups:
    digit = group[0]
    count = len(group)
    # On utilise modulo pour gérer les dépassements
    letters = mapping[digit]
    letter = letters[(count - 1) % len(letters)]
    result += letter

print("Message :", result)