entree = input("Entrez la note de l'étudiant : ")
try:
    points = float(entree)
    if 0 <= points <= 20:
        if points < 10:
            print("Refusé")
        else:
            print("Admis")
    else:
        print("La note doit être entre 0 et 20.")
except ValueError:
    print("Saisie invalide.")

actif = True
while actif:
    phrase = input("Tapez un message (ou 'stop' pour quitter) : ").strip()
    actif = phrase.lower() != "stop"
    if actif and phrase != "":
        print("Vous avez saisi :", phrase)
print("Boucle terminée, mot-clé détecté.")

for decalage in range(5):
    print("Nombre", decalage + 1)
print("De 2 en 2  :", [2 * k for k in range(5)])
print("Décroissant :", list(reversed(range(1, 11))))

for place, fruit in enumerate(["pomme", "banane", "cerise"]):
    print(place + 1, "→", fruit)
