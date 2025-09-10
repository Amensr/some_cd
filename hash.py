import hashlib

contenu = input("Veuillez entrer le contenu que vous désirez hasher: ")
print("======================== Menu de hashage =======================")
print("||1. md5                                                      ||")
print("||2. SHA1                                                     ||")
print("||3. SHA256                                                   ||")
print("||4. SHA512                                                   ||")
print("||5. BLAKE2b                                                  ||")
print("||6. BLAKE2s                                                  ||")
print("||7. SHA3_256                                                 ||")
print("||8. SHA3_512                                                 ||")
print("||9. SHA384                                                   ||")
print("================================================================")

choix = int(input("Veuillez choisir une option (1-9): "))

if choix == 1:
    hash_result = hashlib.md5(contenu.encode()).hexdigest()
    algo = "md5"
elif choix == 2:
    hash_result = hashlib.sha1(contenu.encode()).hexdigest()
    algo = "sha1"
elif choix == 3:
    hash_result = hashlib.sha256(contenu.encode()).hexdigest()
    algo = "sha256"
elif choix == 4:
    hash_result = hashlib.sha512(contenu.encode()).hexdigest()
    algo = "sha512"
elif choix == 5:
    hash_result = hashlib.blake2b(contenu.encode()).hexdigest()
    algo = "blake2b"
elif choix == 6:
    hash_result = hashlib.blake2s(contenu.encode()).hexdigest()
    algo = "blake2s"
elif choix == 7:
    hash_result = hashlib.sha3_256(contenu.encode()).hexdigest()
    algo = "sha3_256"
elif choix == 8:
    hash_result = hashlib.sha3_512(contenu.encode()).hexdigest()
    algo = "sha3_512"
elif choix == 9:
    hash_result = hashlib.sha384(contenu.encode()).hexdigest()
    algo = "sha384"
else:
    print("❌ Choix invalide. Veuillez sélectionner une option valide.")
    exit()

print(f"✅ Le hashage {algo} de votre contenu est : {hash_result}")


#=============================================================================
# Script de hashage de contenu avec plusieurs algorithmes
#=============================================================================  
#import hashlib

#contenu = input("Veuillez entrer le contenu que vous désirez hasher: ")

#algos = {
 #   1: ("md5", hashlib.md5),
 #   2: ("sha1", hashlib.sha1),
  #  3: ("sha256", hashlib.sha256),
  #  4: ("sha512", hashlib.sha512),
  #  5: ("blake2b", hashlib.blake2b),
  #  6: ("blake2s", hashlib.blake2s),
  #  7: ("sha3_256", hashlib.sha3_256),
  #  8: ("sha3_512", hashlib.sha3_512),
  #  9: ("sha384", hashlib.sha384)
#}

#for k, v in algos.items():
#    print(f"{k}. {v[0]}")

#choix = int(input("Veuillez choisir une option (1-9): "))

#if choix in algos:
 #   algo_name, algo_func = algos[choix]
#    hash_result = algo_func(contenu.encode()).hexdigest()
 #   print(f"✅ Le hashage {algo_name} de votre contenu est : {hash_result}")
#else:
 #   print("❌ Choix invalide.")


#============================================================================================================================
#| Algorithme               | Longueur du hash   | Sécurité                               | Usage courant                   |
#| ------------------------ | ------------------ | -------------------------------------- | ------------------------------- |
#| MD5                      | 128 bits (32 hex)  | Cassé (collisions faciles)             | Intégrité simple (non sécurisé) |
#| SHA-1                    | 160 bits (40 hex)  | Cassé (Google a trouvé des collisions) | Anciennes applis                |
#| SHA-256                  | 256 bits (64 hex)  | Sécurisé                               | Blockchain, TLS, certificats    |
#| SHA-512                  | 512 bits (128 hex) | Sécurisé                               | Signatures numériques           |
#| SHA-3                    | 224–512 bits       | Très sécurisé                          | Applications modernes           |
#| bcrypt / scrypt / Argon2 | Variable           | Sécurisé (ralenti exprès)              | Hashage de mots de passe        |
