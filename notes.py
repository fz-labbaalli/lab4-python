MAXIMUM = 20
LIMITE = 10


def analyser(entree):
    try:
        points = float(entree)
    except ValueError:
        return None, "  Valeur incorrecte, merci d'entrer un nombre."
    if not 0 <= points <= MAXIMUM:
        return None, f"  La note doit être entre 0 et {MAXIMUM}."
    return points, None


def lire_notes():
    carnet = []
    ouvert = True
    while ouvert and len(carnet) < LIMITE:
        entree = input("Entrez une note ou 'stop' : ").strip()
        entree = entree.replace(",", ".")
        if entree.lower() == "stop":
            ouvert = False
        else:
            points, erreur = analyser(entree)
            if erreur:
                print(erreur)
            else:
                carnet.append(points)
    if ouvert:
        print(f"Maximum de {LIMITE} notes atteint.")
    return carnet


def qualifier(score):
    if score < 10:
        return "Insuffisant"
    if score < 12:
        return "Passable"
    if score < 14:
        return "Assez bien"
    if score < 16:
        return "Bien"
    return "Très bien"


def graphique(points):
    cases = ["█" if i < int(points) else "░" for i in range(MAXIMUM)]
    return "".join(cases)


def bilan(carnet):
    print()
    recus = 0
    for position, points in enumerate(carnet, start=1):
        if points >= 10:
            recus += 1
            etat = "Admis"
        else:
            etat = "Refusé"
        print("Étudiant {:>2}  {}  {:>5.2f}  {}".format(
            position, graphique(points), points, etat))

    score = sum(carnet) / len(carnet)
    tri = sorted(carnet)
    print()
    print(f"Moyenne : {score:.2f} / {MAXIMUM} → {qualifier(score)}")
    print(f"Admis   : {recus} sur {len(carnet)}")
    print(f"Min/max : {tri[0]:g} / {tri[-1]:g}")


def main():
    print("=== Bilan des notes ===")
    carnet = lire_notes()
    if len(carnet) == 0:
        print("Aucune note saisie.")
    else:
        bilan(carnet)


if __name__ == "__main__":
    main()
