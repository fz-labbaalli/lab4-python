# Conditions et boucles (Lab 4)

## Présentation

Deux programmes : `lab4_flux.py` pour les exercices de base et `notes.py` pour le bilan d'une classe.

## Lancer

Python 3.8 ou plus.

```bash
python lab4_flux.py
python notes.py
```

## Utiliser le bilan

1. Saisir une note entre 0 et 20, avec un point ou une virgule.
2. Recommencer, jusqu'à 10 notes.
3. Taper `stop` pour voir les jauges, la moyenne, les admis, le minimum et le maximum.

Une valeur incorrecte affiche un message et la question revient.

## Mentions

| Moyenne inférieure à | Mention |
|---:|---|
| 10 | Insuffisant |
| 12 | Passable |
| 14 | Assez bien |
| 16 | Bien |
| sinon | Très bien |

## Exemple

![bilan](assets/notes.svg)

## Organisation du code

- La boucle de saisie est pilotée par la variable `ouvert`.
- La fonction `analyser` retourne soit la note, soit le message d'erreur.
- Les jauges sont construites case par case.

## Tests

`python -m unittest -v` exécute 5 tests, lancés aussi par GitHub Actions.
