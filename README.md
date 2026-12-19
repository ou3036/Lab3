# TP héritage

## Description

Ce projet contient deux exercices sur l'héritage en Python :

1. **Gestion des employés** : employés, managers et développeurs.
2. **Bibliothèque** : documents, livres et magazines.

## Prérequis

- Python 3 (aucune bibliothèque externe)

## Exécution

```
python employes.py
python bibliotheque.py
```

## Exercice 1 : gestion des employés

| Classe | Hérite de | Attribut propre | Salaire total |
|---|---|---|---|
| `Employe` | - | - | salaire de base |
| `Manager` | `Employe` | `prime` | salaire de base + prime |
| `Developpeur` | `Employe` | `technologie` | salaire de base + 500 (Python) ou 300 (autre) |

Résultat :

```
Alice gagne 2000 €
Bob gagne 3300 €
Charlie gagne 2700 €
```

## Exercice 2 : bibliothèque

| Classe | Hérite de | Attributs propres |
|---|---|---|
| `Document` | - | `titre`, `annee` |
| `Livre` | `Document` | `auteur` |
| `Magazine` | `Document` | `numero` |

Chaque classe possède sa propre version de la méthode `afficher()`.

Résultat :

```
Livre: 1984 par George Orwell (1949)
Magazine: Science & Vie No. 456 (2023)
Livre: Le Petit Prince par Antoine de Saint-Exupéry (1943)
```

## Notions utilisées

- Héritage et appel du constructeur parent avec `super()`
- Redéfinition de méthodes
- Polymorphisme
- Représentation textuelle avec `__str__`

## Auteur

Ouabd Amina