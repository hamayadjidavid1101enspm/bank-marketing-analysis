# Guide pratique pour construire 02.modelisation.ipynb

Date : 6 avril 2026

## 1. But du document

Ce document explique comment mettre en place la suite du travail dans `02.modelisation.ipynb` afin d'arriver a l'objectif final du projet : produire une analyse de donnees propre, une modelisation reproductible, une interpretation metier claire et un projet publiable sur GitHub.

## 2. Point de depart actuel

A ce stade, le projet a deja avance sur plusieurs points :

- les fichiers CSV sont presents dans le dossier du projet
- plusieurs graphiques ont deja ete generes
- une premiere comparaison de modeles semble deja avoir ete tentee
- le notebook `01.exploration.ipynb` correspond a la phase d'exploration

En revanche, la partie modelisation n'est pas encore structuree dans un notebook propre, relancable de haut en bas et accompagne d'une conclusion finale exploitable pour GitHub.

## 3. Objectif exact de 02.modelisation.ipynb

Le notebook `02.modelisation.ipynb` doit servir a faire 5 choses :

1. preparer les donnees pour le machine learning
2. entrainer plusieurs modeles de classification
3. comparer proprement leurs performances
4. interpreter les resultats obtenus
5. produire des sorties reutilisables dans le rapport final et sur GitHub

Le resultat attendu n'est pas seulement un modele qui tourne. Le resultat attendu est un notebook clair, logique et pedagogique.

## 4. Stack technologique recommandee

Utilise la stack suivante pour rester simple et professionnelle :

- Python
- Jupyter Notebook
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- joblib
- Git et GitHub

Optionnel si tu veux aller plus loin :

- imbalanced-learn pour SMOTE
- xgboost ou lightgbm si tu veux tester des modeles plus avances

## 5. Organisation conseillee du projet

La structure cible du projet peut etre la suivante :

```text
a bank marketing analysis/
|-- data/
|   |-- raw/
|   `-- processed/
|-- figures/
|-- models/
|-- notebooks/
|   |-- 01.exploration.ipynb
|   `-- 02.modelisation.ipynb
|-- reports/
|-- README.md
|-- requirements.txt
`-- .gitignore
```

Si tu ne veux pas encore tout reorganiser, garde au moins ces trois dossiers :

- `figures/` pour les images
- `models/` pour sauvegarder le meilleur modele
- `reports/` pour les documents PDF et les notes

## 6. Plan detaille du notebook 02.modelisation.ipynb

Le plus simple est de construire le notebook par blocs.

### Bloc 1. Titre et objectif du notebook

La premiere cellule Markdown doit expliquer :

- le but du notebook
- le dataset utilise
- la variable cible `y`
- les modeles qui seront compares
- la question metier : predire si un client souscrira a un depot a terme

### Bloc 2. Import des bibliotheques

Ajoute une cellule code pour les imports.

```python
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report,
    RocCurveDisplay,
)
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
import joblib

warnings.filterwarnings("ignore")
```

### Bloc 3. Chargement des donnees

Choisis un seul fichier principal pour la modelisation. Le plus logique ici est :

- `bank-additional-full.csv`

Code conseille :

```python
df = pd.read_csv("bank-additional-full.csv", sep=";")
df.head()
```

Ajoute ensuite des controles simples :

```python
print(df.shape)
print(df.isna().sum().sort_values(ascending=False).head(10))
print(df["y"].value_counts())
```

### Bloc 4. Decision methodologique importante

Avant de lancer le machine learning, decide clairement si tu gardes ou non la variable `duration`.

Pourquoi c'est important :

- `duration` represente la duree de l'appel
- si tu veux predire avant l'appel, cette variable ne doit pas etre utilisee
- si tu la gardes, ton modele peut sembler tres bon mais sera moins realiste en pratique

Recommendation pedagogique :

- fais une premiere version sans `duration`
- si tu veux, fais ensuite une comparaison avec `duration`

Exemple :

```python
df_model = df.copy()
if "duration" in df_model.columns:
    df_model = df_model.drop(columns=["duration"])
```

### Bloc 5. Separation des variables

```python
X = df_model.drop(columns="y")
y = df_model["y"].map({"no": 0, "yes": 1})

categorical_cols = X.select_dtypes(include="object").columns.tolist()
numeric_cols = X.select_dtypes(exclude="object").columns.tolist()

print("Variables numeriques :", numeric_cols)
print("Variables categorielle :", categorical_cols)
```

### Bloc 6. Separation train test

Comme la cible est desequilibree, utilise un split stratifie.

```python
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42,
)

print(X_train.shape, X_test.shape)
print(y_train.mean(), y_test.mean())
```

### Bloc 7. Creation du pipeline de preprocessing

C'est une etape tres importante. Elle permet de rendre le notebook propre et reproductible.

```python
numeric_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ]
)

categorical_transformer = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore")),
    ]
)

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, numeric_cols),
        ("cat", categorical_transformer, categorical_cols),
    ]
)
```

### Bloc 8. Modeles a comparer

Commence avec trois modeles simples et solides :

- Regression Logistique
- Random Forest
- Gradient Boosting

```python
models = {
    "logistic_regression": LogisticRegression(max_iter=1000, class_weight="balanced"),
    "random_forest": RandomForestClassifier(
        n_estimators=300,
        random_state=42,
        class_weight="balanced"
    ),
    "gradient_boosting": GradientBoostingClassifier(random_state=42),
}
```

### Bloc 9. Fonction d'evaluation unique

Le plus propre est d'utiliser une fonction pour eviter de dupliquer le code.

```python
def evaluate_model(name, model, X_train, X_test, y_train, y_test):
    pipeline = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("model", model),
        ]
    )

    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)
    y_proba = pipeline.predict_proba(X_test)[:, 1] if hasattr(pipeline, "predict_proba") else None

    results = {
        "model": name,
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred),
        "recall": recall_score(y_test, y_pred),
        "f1": f1_score(y_test, y_pred),
    }

    if y_proba is not None:
        results["roc_auc"] = roc_auc_score(y_test, y_proba)

    return pipeline, results, y_pred, y_proba
```

### Bloc 10. Boucle d'entrainement

```python
all_results = []
trained_models = {}
predictions = {}
probabilities = {}

for name, model in models.items():
    pipeline, results, y_pred, y_proba = evaluate_model(
        name, model, X_train, X_test, y_train, y_test
    )
    trained_models[name] = pipeline
    predictions[name] = y_pred
    probabilities[name] = y_proba
    all_results.append(results)

results_df = pd.DataFrame(all_results).sort_values("roc_auc", ascending=False)
results_df
```

### Bloc 11. Visualisation des performances

Tu dois absolument produire des sorties claires pour le rapport final.

1. tableau comparatif des metriques
2. matrices de confusion
3. courbes ROC
4. eventuellement precision recall curve

N'oublie pas de creer le dossier `figures/` avant de sauvegarder.

```python
Path("figures").mkdir(exist_ok=True)
```

Exemple pour les courbes ROC :

```python
plt.figure(figsize=(8, 6))

for name, y_proba in probabilities.items():
    if y_proba is not None:
        RocCurveDisplay.from_predictions(y_test, y_proba, name=name)

plt.title("ROC curves")
plt.savefig("figures/roc_models.png", dpi=150, bbox_inches="tight")
plt.show()
```

### Bloc 12. Choix du meilleur modele

Le meilleur modele ne doit pas etre choisi seulement avec l'accuracy.

Dans ce dataset, la cible est desequilibree. Donc tu dois surtout regarder :

- ROC AUC
- recall de la classe positive
- F1 score
- matrice de confusion

Regle simple :

- si tu veux detecter un maximum de futurs souscripteurs, privilegie le recall
- si tu veux limiter les faux positifs, regarde aussi la precision

### Bloc 13. Ajustement du seuil de decision

Cette partie est tres utile si tu veux aller plus loin dans la qualite du travail.

Par defaut, beaucoup de modeles classent en `yes` si la probabilite est superieure a 0.5. Mais ce seuil n'est pas toujours optimal.

Tu peux tester plusieurs seuils :

```python
best_name = results_df.iloc[0]["model"]
best_pipeline = trained_models[best_name]
best_proba = probabilities[best_name]

thresholds = np.arange(0.1, 0.9, 0.05)
rows = []

for threshold in thresholds:
    y_pred_threshold = (best_proba >= threshold).astype(int)
    rows.append({
        "threshold": threshold,
        "precision": precision_score(y_test, y_pred_threshold),
        "recall": recall_score(y_test, y_pred_threshold),
        "f1": f1_score(y_test, y_pred_threshold),
    })

threshold_df = pd.DataFrame(rows)
threshold_df
```

Cette table peut t'aider a choisir un seuil plus adapte a l'objectif metier.

### Bloc 14. Interpretation des variables importantes

Si le meilleur modele est un Random Forest, tu peux extraire l'importance des variables. Si le meilleur modele est une regression logistique, tu peux interprete les coefficients apres encodage. Si le meilleur modele est un boosting, il faut expliquer l'importance avec prudence.

L'important ici n'est pas seulement de montrer un graphique. Il faut surtout expliquer ce qu'il veut dire et ses limites.

### Bloc 15. Sauvegarde du meilleur modele

Cree un dossier `models/` et sauvegarde le meilleur pipeline complet.

```python
Path("models").mkdir(exist_ok=True)
joblib.dump(best_pipeline, "models/best_model.joblib")
```

Tu peux aussi sauvegarder le tableau de resultats :

```python
results_df.to_csv("models/model_comparison.csv", index=False)
```

### Bloc 16. Conclusion finale dans le notebook

La derniere cellule Markdown doit repondre a ces questions :

- quel modele est le plus performant
- quelles metriques justifient ce choix
- quelles variables semblent les plus influentes
- quelles limites du travail doivent etre reconnues
- quelle recommandation metier peut etre formulee

## 7. Ce que tu dois absolument ecrire dans la conclusion

Ta conclusion finale ne doit pas seulement dire : "Gradient Boosting est meilleur". Elle doit ressembler a un mini rapport.

Exemple de structure :

- rappel de l'objectif
- meilleur modele retenu
- justification par les metriques
- observation sur le desequilibre de la cible
- prudence sur la variable `duration`
- recommandation metier
- prochaines ameliorations possibles

## 8. Erreurs a eviter dans 02.modelisation.ipynb

Voici les erreurs les plus frequentes a eviter :

- oublier de creer `figures/` avant `savefig`
- evaluer un modele seulement avec l'accuracy
- laisser la variable `duration` sans justification
- faire du preprocessing a la main hors pipeline
- ne pas expliquer les graphes et les tableaux
- ne pas sauvegarder le meilleur modele
- ne pas relier les resultats a la question metier

## 9. Livrables attendus a la fin

Quand `02.modelisation.ipynb` sera termine, tu dois avoir :

- un notebook de modelisation clair et propre
- un dossier `figures/` avec les images importantes
- un dossier `models/` avec le meilleur modele
- un fichier `README.md` qui resume le projet
- un fichier `requirements.txt`
- un depot Git proprement organise

## 10. Etapes finales pour GitHub

Une fois les notebooks termines, prepare la mise en ligne.

### README

Le `README.md` doit contenir :

- le contexte du projet
- l'objectif metier
- les datasets utilises
- la stack technologique
- les etapes de l'analyse
- les principaux resultats
- les limites
- comment relancer le projet

### requirements.txt

Tu peux le generer avec :

```powershell
pip freeze > requirements.txt
```

### .gitignore

Ajoute au minimum :

```text
.venv/
__pycache__/
.ipynb_checkpoints/
*.joblib
```

### Commandes Git minimales

```powershell
git init
git add .
git commit -m "Ajout de l'exploration et de la modelisation"
git branch -M main
git remote add origin https://github.com/ton-username/ton-repo.git
git push -u origin main
```

## 11. Definition de fin de travail

Tu pourras considerer que le projet est vraiment termine si tu peux repondre oui a toutes ces questions :

- est-ce que `01.exploration.ipynb` est propre
- est-ce que `02.modelisation.ipynb` tourne du debut a la fin sans erreur
- est-ce que les figures sont bien sauvegardees
- est-ce que le meilleur modele est sauvegarde
- est-ce qu'il y a une conclusion metier claire
- est-ce que le `README.md` explique le projet
- est-ce que le depot GitHub est publiable

## 12. Conclusion generale

La suite du travail doit transformer les essais deja realises en une vraie demarche de data analysis. Le notebook `02.modelisation.ipynb` est la piece qui manque pour passer d'une simple exploration a un projet complet. Si tu suis les blocs de ce guide dans l'ordre, tu pourras arriver a un resultat final beaucoup plus solide : un projet lisible, reproductible, interpretable et presentable sur GitHub.
