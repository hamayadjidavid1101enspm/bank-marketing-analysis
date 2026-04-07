# Bank Marketing Analysis

Analyse exploratoire et modelisation d'un dataset de marketing bancaire portugais afin de predire si un client souscrira ou non a un depot a terme.

## Objectif

L'objectif du projet est de construire une demarche complete de data analysis, depuis l'exploration des donnees jusqu'a la comparaison de plusieurs modeles de classification, avec une presentation suffisamment propre pour etre partagee sur GitHub.

La variable cible est `y` :

- `yes` : le client souscrit au depot a terme
- `no` : le client ne souscrit pas

## Dataset utilise

Le dataset principal utilise dans ce projet est :

- `data/raw/bank-additional-full.csv`

Il contient :

- `41 188` lignes
- `21` colonnes
- une cible desequilibree : environ `88.73 %` de `no` contre `11.27 %` de `yes`

Ce desequilibre justifie l'utilisation de metriques plus informatives que la seule accuracy.

## Ce que contient le projet

Le projet est organise autour de deux notebooks :

- [01.exploration.ipynb](notebooks/01.exploration.ipynb) : exploration des donnees, visualisations, premiers constats
- [02.modelisation.ipynb](notebooks/02.modelisation.ipynb) : preprocessing, entrainement, comparaison de modeles, interpretation et sauvegarde

## Structure du projet

```text
Bank marketing analysis/
├── data/
│   ├── raw/
│   └── source_archives/
├── figures/
├── models/
├── notebooks/
│   ├── 01.exploration.ipynb
│   └── 02.modelisation.ipynb
├── reports/
├── .gitignore
└── README.md
```

## Stack utilisee

- Python
- Jupyter Notebook
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- joblib

## Demarche suivie

### 1. Exploration des donnees

Le notebook d'exploration permet de :

- charger et inspecter le dataset principal
- verifier les types de variables
- examiner les valeurs manquantes et les modalites `unknown`
- analyser la distribution de la cible
- visualiser les variables numeriques
- etudier les correlations
- comparer certains comportements selon la classe cible

### 2. Modelisation

Le notebook de modelisation met en place :

- une separation train/test avec stratification
- un pipeline de preprocessing avec `ColumnTransformer`
- l'imputation des valeurs manquantes
- l'encodage des variables categorielle
- la standardisation des variables numeriques
- la comparaison de plusieurs modeles de classification

Les modeles compares sont :

- Logistic Regression
- Random Forest
- Gradient Boosting

## Resultats actuels

Les performances enregistrees dans [model_comparison.csv](models/model_comparison.csv) donnent les tendances suivantes :

| Modele | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---:|---:|---:|---:|---:|
| Gradient Boosting | 0.9011 | 0.6728 | 0.2371 | 0.3506 | 0.8091 |
| Random Forest | 0.8898 | 0.5105 | 0.5237 | 0.5170 | 0.8012 |
| Logistic Regression | 0.8352 | 0.3679 | 0.6455 | 0.4687 | 0.8009 |

Lecture rapide :

- `Gradient Boosting` obtient la meilleure `ROC-AUC`
- `Random Forest` presente un meilleur compromis precision / recall que `Gradient Boosting`
- `Logistic Regression` detecte davantage de positifs mais avec une precision plus faible

Autrement dit, le meilleur modele depend du critere metier privilegie :

- si l'on veut maximiser la qualite globale du classement, `Gradient Boosting` est interessant
- si l'on veut un meilleur equilibre sur la detection des `yes`, `Random Forest` est plus convaincant

## Choix methodologique important

La variable `duration` a ete exclue de la modelisation principale.

Pourquoi :

- elle represente la duree de l'appel
- elle est connue apres l'appel, pas avant
- la conserver introduirait une fuite d'information si l'objectif est de faire une prediction realiste

Ce choix rend le projet plus credible d'un point de vue metier.

## Figures disponibles

Le dossier [figures](figures/) contient deja plusieurs sorties utiles :

- distribution de la variable cible
- distributions numeriques
- matrice de correlation
- boxplots par classe
- taux de souscription par metier
- heatmap de souscription
- comparaison des metriques des modeles
- courbes ROC
- matrice de confusion du meilleur modele
- importance des variables
- analyse du seuil de decision

## Fichiers produits

Le dossier [models](models/) contient :

- [best_model.joblib](models/best_model.joblib)
- [model_comparison.csv](models/model_comparison.csv)
- [best_model_feature_importance.csv](models/best_model_feature_importance.csv)

## Comment lancer le projet

### 1. Installer les dependances principales

Le projet fournit un fichier `requirements.txt`.

Installation recommandee :

```powershell
pip install -r requirements.txt
```

### 2. Ouvrir le projet

Ouvre le dossier racine dans VS Code ou Jupyter.

### 3. Executer les notebooks

Ordre recommande :

1. [01.exploration.ipynb](notebooks/01.exploration.ipynb)
2. [02.modelisation.ipynb](notebooks/02.modelisation.ipynb)

## Limites actuelles

- la cible est desequilibree
- le choix final du meilleur modele depend du besoin metier exact
- il n'y a pas encore de validation temporelle, alors que le dataset est ordonne par date
- le projet peut encore etre enrichi par du tuning d'hyperparametres

## Pistes d'amelioration

- ajouter une validation croisee ou temporelle
- tester `class_weight`, `SMOTE` ou d'autres strategies de reequilibrage
- ajuster plus finement le seuil de decision
- enrichir la section interpretation metier
- publier le depot sur GitHub avec captures et resultats finaux

## Conclusion

Le projet dispose maintenant d'une base propre avec une exploration structuree, une phase de modelisation relancable et des resultats deja exploitables. La suite logique consiste a finaliser la presentation GitHub, figer les dependances et publier le depot.
