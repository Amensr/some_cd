# Enregistre ceci dans try_decode.py et exécute: python3 try_decode.py
import re
from textwrap import wrap

# Remplace par ton texte OCR (ou colle le texte ici)
text = """Avendre charmante maison a Chevilly 5 pieces
1 chambre.1 sous-sol et1 garage. douche sur terrasse
toilette, buanderie + evier.separe par1 porte.salon
spacieux et meubles. A l'etage cuisine equipee.
etveranda.salle a manger.1 chambre de 15m2
une salle de bain + 1 douche. A l'etage chm. ami
petit bureau cabinet de toilette dressing."""

def bits_to_ascii(bitstr, size=8):
    out = []
    for chunk in wrap(bitstr, size):
        if len(chunk) != size: 
            continue
        val = int(chunk, 2)
        if 32 <= val <= 126:
            out.append(chr(val))
        else:
            out.append('?')
    return ''.join(out)

# 1) mot -> bit (word endswith dot -> 1)
words = re.split(r'\s+', text)
bits_w = ''.join('1' if w.endswith('.') else '0' for w in words)
print("Heuristique mots->bits (8b):", bits_to_ascii(bits_w, 8))
print("bits string:", bits_w)

# try 7-bit and 8-bit
for s in (7,8):
    print(f"mots->bits as {s}-bit:", bits_to_ascii(bits_w, s))

# 2) phrases (split by '.') -> first chars
segs = [seg.strip() for seg in text.split('.') if seg.strip()]
firsts = ''.join(seg[0] for seg in segs)
print("Premier char de chaque segment:", firsts)

# 3) count points per line (map 1->A, 2->B etc)
lines = text.splitlines()
counts = [line.count('.') for line in lines]
map_letters = ''.join(chr(64+c) if 1<=c<=26 else str(c) for c in counts)
print("Points par ligne:", counts, "=>", map_letters)

# 4) positions (indexes) of '.' per line -> list
positions = [[i for i,ch in enumerate(line) if ch=='.'] for line in lines]
print("Positions des points par ligne:", positions)

# 5) whole-text: take sequence of characters and mark '.'=1 else 0, then try ascii
bitstream = ''.join('1' if ch=='.' else '0' for ch in text)
print("Long bitstream len:", len(bitstream))
for s in (7,8):
    print(f"bitstream->{s}-bit ascii:", bits_to_ascii(bitstream, s))
