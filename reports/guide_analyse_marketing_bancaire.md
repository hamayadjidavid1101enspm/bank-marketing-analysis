# Guide Pratique d'Analyse de Donnees

## Projet : Marketing bancaire

Date : 5 avril 2026

Ce document t'explique, pas a pas, comment mener une analyse de donnees sur le dataset de marketing bancaire portugais, construire un projet propre, interpreter les resultats, puis publier le travail sur GitHub. Il est ecrit pour une personne debutante, avec un ton tres pratique.

## 1. Contexte du dataset

Les donnees concernent des campagnes de marketing direct menees par telephone par une banque portugaise. L'objectif est de predire si un client va souscrire ou non a un depot a terme. La variable cible est `y`, avec deux valeurs possibles :

- `yes` : le client souscrit
- `no` : le client ne souscrit pas

Dans le dossier de travail actuel, le fichier le plus riche est `bank-additional-full.csv`. Il contient 41 188 lignes et 21 colonnes, dont la variable cible `y`.

## 2. Reponse a ta question : est-ce que le travail deja fait repond a l'objectif ?

Non, pas encore completement.

Le travail deja realise est un bon debut, mais il ne repond qu'en partie a l'objectif final. D'apres le contenu actuel du dossier, voici ce qui a deja ete fait :

- les donnees ont ete extraites et sont disponibles en CSV
- plusieurs graphiques d'exploration ont deja ete generes
- une premiere comparaison de modeles a ete realisee
- une importance des variables a ete produite

En revanche, il manque encore plusieurs elements essentiels pour dire que le projet est vraiment termine, propre et publiable sur GitHub :

- le notebook principal n'est pas encore reconstruit de maniere reproductible
- il n'y a pas encore de code source organise pour relancer toute l'analyse
- il n'y a pas pas encore de `README.md` expliquant le projet
- il n'y a pas encore de fichier d'environnement comme `requirements.txt`
- il n'y a pas encore de structure Git claire
- il n'y a pas encore de conclusion metier redigee proprement

En d'autres termes, l'analyse a commence, mais le projet n'est pas encore transforme en livrable complet.

## 3. Ce qui a deja ete observe dans le travail actuel

Le dossier contient deja plusieurs visuels utiles. Ils montrent qu'une partie de l'exploration et de la modelisation a bien ete lancee.

![Distribution de la variable cible](../figures/target_distribution.png)

La variable cible est tres desequilibree : environ 88,7 % de `no` contre 11,3 % de `yes`. Cela veut dire qu'il faut eviter de juger le modele uniquement avec l'accuracy.

![Evaluation des modeles](../figures/evaluation.png)

Les courbes ROC deja generees montrent qu'un `Gradient Boosting` semble etre le meilleur des trois modeles compares, avec une AUC d'environ `0.800`, devant `Random Forest` a `0.775` et la `Regression Logistique` a `0.757`.

La matrice de confusion du `Random Forest` montre aussi une limite importante : meme si le modele classe bien beaucoup de cas `no`, il manque encore une partie importante des vrais `yes`. Cela signifie que le modele peut etre utile, mais qu'il doit encore etre ajuste si l'objectif est de mieux detecter les clients susceptibles de souscrire.

![Importance des variables](../figures/feature_importance.png)

Les variables qui ressortent deja comme importantes sont notamment `euribor3m`, `campaign`, `age`, `nr.employed` et `emp.var.rate`. Cela donne de bonnes pistes d'interpretation, mais ces resultats doivent etre documentes et relies a une question metier claire.

## 4. Stack technologique recommandee

Voici la stack la plus adaptee pour un debutant qui veut faire un travail propre, comprehensible et publiable.

| Besoin | Outil recommande | Pourquoi |
|---|---|---|
| Langage | Python | Le standard le plus utilise en analyse de donnees |
| Exploration | Jupyter Notebook | Ideal pour apprendre et melanger code, texte et graphiques |
| Manipulation des donnees | pandas, numpy | Pour charger, nettoyer et transformer les donnees |
| Visualisation | matplotlib, seaborn | Pour produire des graphiques lisibles |
| Machine learning | scikit-learn | Pour construire les modeles de classification |
| Gestion du desequilibre | imbalanced-learn | Utile si tu veux tester du sur-echantillonnage comme SMOTE |
| Sauvegarde de modeles | joblib | Pour enregistrer un modele entraine |
| Versionning | Git | Pour suivre les modifications du projet |
| Publication | GitHub | Pour rendre le projet visible et partageable |
| Editeur | VS Code | Pratique pour coder, utiliser Git et manipuler les notebooks |

## 5. Structure de projet conseillee

Je te conseille d'organiser ton projet comme ceci :

```text
bank-marketing-analysis/
├── data/
│   ├── raw/
│   └── processed/
├── figures/
├── notebooks/
│   ├── 01_exploration.ipynb
│   └── 02_modelisation.ipynb
├── src/
│   ├── data_preparation.py
│   ├── train.py
│   └── evaluate.py
├── reports/
│   ├── guide_analyse_marketing_bancaire.md
│   └── guide_analyse_marketing_bancaire.pdf
├── README.md
├── requirements.txt
└── .gitignore
```

Cette structure permet de separer les donnees, les notebooks, les figures, le code source et les documents.

## 6. Etape par etape pour atteindre l'objectif

### Etape 1. Preparer l'environnement de travail

Installe Python si ce n'est pas deja fait, puis cree un environnement virtuel pour isoler les dependances du projet.

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install pandas numpy matplotlib seaborn scikit-learn imbalanced-learn jupyter joblib
```

Ensuite, cree un fichier `requirements.txt` :

```powershell
pip freeze > requirements.txt
```

Resultat attendu : tu peux lancer Python et importer les bibliotheques sans erreur.

### Etape 2. Organiser les fichiers du projet

Place les CSV originaux dans `data/raw/`. Garde les donnees transformees dans `data/processed/`. Place toutes les figures dans `figures/`.

L'idee importante est la suivante : les donnees brutes ne doivent pas etre modifiees directement. Si tu nettoies des donnees, tu enregistres le resultat dans un autre dossier.

### Etape 3. Initialiser Git des le debut

Dans le dossier du projet :

```powershell
git init
git add .
git commit -m "Initialisation du projet bank marketing analysis"
```

Ajoute aussi un fichier `.gitignore` pour eviter d'envoyer les fichiers inutiles :

```text
.venv/
__pycache__/
.ipynb_checkpoints/
*.pkl
*.joblib
```

Resultat attendu : ton projet commence a avoir un historique clair.

### Etape 4. Comprendre les donnees avant de modeliser

Avant de construire un modele, il faut comprendre les variables.

Tu dois identifier :

- la variable cible `y`
- les variables numeriques
- les variables categorielle
- les valeurs manquantes ou inconnues
- les variables potentiellement sensibles ou difficiles a interpreter

Exemple de cellule utile dans le notebook :

```python
import pandas as pd

df = pd.read_csv("data/raw/bank-additional-full.csv", sep=";")
print(df.shape)
print(df.head())
print(df.info())
print(df["y"].value_counts(normalize=True))
```

Resultat attendu : tu sais ce que contient le dataset, combien il y a de lignes et quelles colonnes sont disponibles.

### Etape 5. Faire une analyse exploratoire des donnees

L'analyse exploratoire doit repondre a des questions simples :

- combien de clients ont souscrit
- quelles categories de clients souscrivent le plus
- quelles variables numeriques semblent distinguer `yes` et `no`
- quelles variables sont fortement correlees

Quelques graphiques utiles :

- distribution de la variable cible
- repartition des souscriptions par metier
- boxplots pour `age`, `campaign`, `duration`
- matrice de correlation des variables numeriques

Important : un graphique n'a de valeur que s'il est accompagne d'une interpretation claire.

### Etape 6. Nettoyer et preparer les donnees

Cette etape consiste a rendre les donnees exploitables pour les modeles.

Actions a prevoir :

- verifier les doublons
- traiter les modalites `unknown`
- encoder les variables categorielle
- separer `X` et `y`
- creer un jeu d'entrainement et un jeu de test

Exemple :

```python
from sklearn.model_selection import train_test_split

X = df.drop(columns="y")
y = df["y"].map({"no": 0, "yes": 1})

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, stratify=y, random_state=42
)
```

### Etape 7. Faire attention aux pieges methodologiques

Il y a au moins quatre pieges importants dans ce dataset :

1. `y` est desequilibree, donc une accuracy elevee peut etre trompeuse.
2. La variable `duration` est tres delicate. Si ton objectif est de predire avant l'appel, tu ne dois pas l'utiliser, car sa valeur n'est connue qu'apres l'appel.
3. Le dataset est trie par date. Si tu veux une logique metier plus realiste, tu peux tester une validation temporelle au lieu d'un simple melange aleatoire.
4. Certaines variables macroeconomiques sont fortement correlees entre elles, donc il faut interpreter les importances avec prudence.

Ces points doivent apparaitre dans le rapport final. C'est un signe de maturite analytique.

### Etape 8. Construire un pipeline de preprocessing

Le plus propre est d'utiliser `ColumnTransformer` et `Pipeline` de `scikit-learn`.

Pourquoi ? Parce que cela rend ton projet reproductible et evite de faire des transformations differentes entre l'entrainement et le test.

Tu peux :

- standardiser les variables numeriques pour certains modeles
- encoder les variables categorielle avec `OneHotEncoder`
- enchainer cela avec un classifieur

### Etape 9. Creer un modele de base

Commence toujours par un modele simple. La regression logistique est un bon point de depart.

L'objectif d'un modele de base n'est pas d'etre parfait. Il sert a avoir une reference pour savoir si les modeles plus complexes apportent un vrai gain.

### Etape 10. Comparer plusieurs modeles

Je te conseille de comparer au minimum :

- Regression Logistique
- Random Forest
- Gradient Boosting

Ensuite, si tu veux aller plus loin :

- XGBoost ou LightGBM
- gestion du desequilibre avec `class_weight` ou SMOTE
- ajustement du seuil de decision

### Etape 11. Evaluer les modeles correctement

Vu le desequilibre de la cible, ne te limite pas a l'accuracy.

Les metriques a regarder sont :

- ROC-AUC
- Precision
- Recall
- F1-score
- matrice de confusion
- idealement PR-AUC

Si ton but metier est de mieux detecter les clients susceptibles de souscrire, alors le `recall` sur la classe positive devient tres important.

### Etape 12. Interpreter les resultats

Une bonne analyse ne s'arrete pas a "le modele marche". Elle doit repondre a :

- quel modele semble le meilleur et pourquoi
- quelles variables influencent le plus la prediction
- quelles limites restent presentes
- quelle recommandation metier peut etre tiree

Exemple d'interpretation a partir du travail actuel :

- `Gradient Boosting` semble etre le meilleur modele parmi ceux compares
- certaines variables economiques paraissent tres influentes
- la classe `yes` reste difficile a detecter
- il faudra peut-etre ajuster le seuil ou privilegier le rappel plutot que l'accuracy

### Etape 13. Rediger une conclusion metier

Cette partie est indispensable si tu veux presenter un vrai projet.

Une conclusion utile doit dire :

- ce que les donnees montrent
- ce que le meilleur modele permet de faire
- ce qu'il ne faut pas sur-interpreter
- quelle decision metier pourrait etre prise

Exemple : la banque peut utiliser le modele pour mieux cibler certains profils, mais elle doit rester prudente car le modele ne detecte pas encore tous les futurs souscripteurs.

### Etape 14. Transformer le travail en projet GitHub

Pour publier proprement sur GitHub, il faut au minimum :

- un `README.md`
- un ou deux notebooks bien commentes
- les figures enregistrees dans `figures/`
- un `requirements.txt`
- une structure de projet claire
- une conclusion ecrite

Ton `README.md` doit expliquer :

- le contexte du dataset
- l'objectif du projet
- la stack utilisee
- comment installer les dependances
- comment lancer l'analyse
- les principaux resultats
- les limites du travail

### Etape 15. Publier sur GitHub

Une fois ton depot cree sur GitHub :

```powershell
git branch -M main
git remote add origin https://github.com/TON-USERNAME/bank-marketing-analysis.git
git add .
git commit -m "Ajout de l'analyse du dataset bank marketing"
git push -u origin main
```

Resultat attendu : ton projet est visible en ligne, lisible et reproductible.

## 7. Plan de travail conseille pour un debutant

Si tu debutes, voici un ordre simple et realiste :

1. Jour 1 : installer l'environnement, organiser les fichiers et comprendre le dataset.
2. Jour 2 : faire l'analyse exploratoire et produire les premiers graphiques.
3. Jour 3 : preparer les donnees et construire un premier modele de base.
4. Jour 4 : comparer plusieurs modeles et analyser les metriques.
5. Jour 5 : rediger les conclusions, nettoyer le notebook et preparer GitHub.
6. Jour 6 : publier le depot et relire le projet comme si tu etais un recruteur.

## 8. Checklist finale avant publication

Avant de mettre le projet sur GitHub, verifie que tu peux repondre oui a toutes ces questions :

- est-ce que les donnees sont bien organisees
- est-ce que le notebook peut etre execute de haut en bas sans erreur
- est-ce que les bibliotheques sont listees dans `requirements.txt`
- est-ce que les figures sont enregistrees dans un dossier dedie
- est-ce qu'il y a une vraie interpretation des resultats
- est-ce qu'une conclusion finale est ecrite
- est-ce que le `README.md` explique comment lancer le projet
- est-ce que Git suit correctement les fichiers utiles

## 9. Conclusion finale a ajouter au travail deja fait

Tu m'as demande si ce qui a ete fait jusqu'ici repond a l'objectif. La reponse honnete est : partiellement.

Le travail realise jusqu'a present montre deja des elements solides : les donnees ont ete extraites, plusieurs visualisations utiles ont ete produites, une comparaison de modeles a ete lancee et certaines variables importantes ont ete identifiees. On peut deja observer que la variable cible est desequilibree, que certains profils comme les `students` et `retired` semblent davantage souscrire, et que le `Gradient Boosting` parait le plus performant parmi les modeles testes.

Cependant, l'objectif final n'est pas encore totalement atteint, car le projet n'est pas encore organise comme une analyse complete, reproductible et publiable. Il manque encore un notebook reconstruit proprement, une documentation claire, une structure de depot GitHub, un fichier de dependances et une conclusion metier bien formalisee.

La bonne conclusion a retenir est donc la suivante : le projet est bien engage, mais il doit maintenant etre consolide, structure et documente pour devenir un vrai portfolio de data analysis. La prochaine etape n'est pas seulement de produire d'autres graphes, mais de transformer le travail actuel en projet professionnel, lisible et relancable de bout en bout.

## 10. Recommandation finale

Si tu veux avancer de maniere efficace, je te conseille cet ordre de priorite :

1. reconstruire le notebook `01.exploration.ipynb`
2. creer un notebook `02_modelisation.ipynb`
3. ajouter `README.md`, `requirements.txt` et `.gitignore`
4. deplacer les figures dans un dossier `figures/`
5. initialiser Git puis publier sur GitHub

Quand ces cinq points seront faits, tu auras un projet beaucoup plus fort, plus propre et plus presentable.


