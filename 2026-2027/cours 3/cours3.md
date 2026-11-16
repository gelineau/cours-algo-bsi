## 1 - Rechercher un mot dans une liste

Écrire une fonction qui prend en paramètres un mot et une liste de mots. La fonction doit retourner la position du mot
dans la liste.

Utiliser une boucle, sans utiliser les fonctions de recherche (`in`, `index`, etc.).

Renvoyer None si le mot n'est pas trouvé.

Exemple : avec `["chat", "chien", "oiseau", "poisson", "chien"]` et `"oiseau"`, la fonction doit retourner `2`.

## 2 - Combinaisons de chaînes

Générer une liste de combinaisons à partir de deux chaînes de caractères. Par exemple, générer
`['ad', 'ae', 'bd', 'be', 'cd', 'ce']` à partir des chaînes `"abc"` et `"de"`.

- Avec deux boucles.
- Bonus : avec une list comprehension.

Exemple : `"abc"` et `"de"` → `['ad', 'ae', 'bd', 'be', 'cd', 'ce']`.

## 3 - Lire et comparer des fichiers

- Écrire une fonction qui lit un fichier et calcule, pour chaque ligne :
    - le nombre de caractères de la ligne


- Faire évoluer la fonction pour qu'elle calcule pour chaque ligne :
    - le nombre de caractères
    - le nombre de mots
    - le hash MD5 de la ligne

  Exemple : `"Bonjour le monde\n"` contient 17 caractères (y compris le saut de ligne) et 3 mots.  
  Réfléchir au type de retour de la fonction. Quel objet en python est bien adapté pour contenir ces 3 informations pour
  chaque ligne ?

- Ecrire une fonction qui enregistre ces résultats dans un nouveau fichier « résumé », avec une ligne de résumé par
  ligne du fichier d’origine. Par exemple : `Ligne 1 : caractères=17, mots=3, MD5=...`.

- En réutilisant l'une des fonctions déjà écrites, écrire une fonction qui lit deux fichiers et vérifie s’ils
  contiennent au moins une ligne identique, en comparant leurs hash MD5.

## 4 - Fichiers de log

On dispose d’un [fichier de logs](https://github.com/gelineau/cours-algo-bsi/blob/main/2026-2027/cours%203/logs.txt).

- Établir la liste des chemins d’URL vers lesquels des requêtes POST ont été émises (utiliser `.startswith()`).
- Éliminer les doublons (avec un `if`, puis en utilisant un `set`).
- Bonus : compter combien de fois chaque URL apparaît.
- Bonus 2 : utiliser un `Counter` (`from collections import Counter`).

Par exemple, dans une ligne  
`POST /connexion HTTP/1.1`  
le chemin à retenir est `/connexion`    
Si ce chemin apparaît plusieurs fois, ne le garder qu’une fois dans la liste sans doublons, ou compter son nombre
d'occurrences pour les bonus.

## 5 - Boucle `while` et `break`

Demander des mots à l’utilisateur et, pour chaque mot, afficher sa taille. S’interrompre quand il saisit `"fin"`, en
utilisant l’instruction `break`.

Exemple d’échange :

```text
Mot : chat
Taille : 4
Mot : fin
```

## 6 - Générer des mots de passe robustes

1. Écrire une fonction qui génère un mot de passe d’une taille donnée, composé de minuscules, de majuscules, de chiffres
   et de caractères spéciaux (au moins un caractère de chaque type). Utiliser le module Python `random`.
2. Ecrire une deuxième fonction qui prend en paramètres le nombre de mots de passe voulus, qui les génère (en utilisant
   la fonction écrite au paragraphe précédent) et les écrit dans un fichier texte.

## 7 - Tester la complexité d’un mot de passe

Pour chaque lettre du mot de passe, donner une valeur (par exemple : `1` pour les minuscules, `2` pour les majuscules,
`3` pour les chiffres et `4` pour les caractères spéciaux). Une fois les valeurs additionnées, on obtient la valeur
globale du mot de passe.

- Ajouter une majoration selon la longueur du mot de passe (moins de 6 caractères, coefficient × 1 ; de 6 à 8
  caractères, × 1,5 ; de 9 à 11 caractères, × 2, puis × 2.5).
- Comme une valeur chiffrée n’est pas explicite pour l’utilisateur, afficher « très faible », « faible », « moyen », «
  complexe » ou « très complexe » à la place de la valeur globale.
- Comparaison avec un dictionnaire :
    1. Télécharger deux listes de mots
       (https://github.com/gelineau/cours-algo-bsi/blob/main/2026-2027/cours%203/french.txt
       et https://github.com/gelineau/cours-algo-bsi/blob/main/2026-2027/cours%203/english.txt)
    2. Après avoir calculé la complexité d’un mot de passe, parcourir les fichiers pour vérifier qu’il n’est pas connu.
       Si c’est le cas, avertir l’utilisateur.
    3. Pour affiner la valeur des lettres, s’appuyer sur
       le [tableau de fréquence des caractères de Wikipédia](https://fr.wikipedia.org/wiki/Fr%C3%A9quence_d%27apparition_des_lettres_en_fran%C3%A7ais).
       Plus le pourcentage d’utilisation d’une lettre est élevé (donc plus une lettre est généralement utilisée), moins
       elle a de valeur.

## 8 - `zip` et `enumerate`

Le classement FIFA par pays (au 9/2/2017) est fourni sous forme de deux tableaux :

```python
teams = ['Brésil', 'Argentine', 'Allemagne', 'Chili', 'Belgique']
scores = [1635, 1529, 1433, 1386, 1371]
```

Écrire une fonction qui imprime le classement sous la forme :

```text
1 Brésil : 1635 points
2 Argentine : 1529 points
etc.
```

## 9 - Listes imbriquées

On vous donne deux listes de listes d’entiers, par exemple :

```python
a = [[1, 4, 9], [2, 6]]
b = [[3, 5], [7, 8, 10]]
```

Écrire une fonction qui :

- Fusionne les deux listes en une seule liste plate (c’est-à-dire sans sous-listes).
- Trie la liste obtenue.
- Retourne la liste finale sous forme de tuples de deux éléments consécutifs (par exemple : `[(1, 2), (3, 4), ...]`). Le
  dernier tuple peut contenir un seul élément si la liste a un nombre impair d’éléments.

Avec les listes ci-dessus, le résultat attendu est `[(1, 2), (3, 4), (5, 6), (7, 8), (9, 10)]`.

## 10 - Bonus

Même question si les listes de départ peuvent avoir une profondeur quelconque, par exemple :

```python
a = [[1, [2, [3, 5, [8]]]], [10, 11]]
b = [[4], [6, 7], 12]
```

Il faut donc aussi parcourir les listes qui se trouvent à l’intérieur d’autres listes. Pour cet exemple, une fois les
valeurs aplaties et triées, le résultat attendu est `[(1, 2), (3, 4), (5, 6), (7, 8), (10, 11), (12,)]`.

## 11 - Bonus pour les plus avancés : advent of code 2024

https://adventofcode.com/2024

Se connecter (n'hésitez pas à créer un compte github si vous n'en avez pas encore)
Rejoindre le leaderboard 462223-220291ae
Sauvez le père Noël !

jours 1 et 2 : OK.

jour 3 : conseil : se renseigner sur les regex en Python.

jour4 : OK.

jour 5 et 6 : première étoile faisable, deuxième étoile pour les meilleurs

jour 7 : faisable

...

