# Alice in Wonderland

[![forthebadge](http://forthebadge.com/badges/built-with-swag.svg)](https://forthebadge.com) [![forthebadge](http://forthebadge.com/badges/certified-snoop-lion.svg)](https://forthebadge.com)  [![forthebadge](http://forthebadge.com/badges/fo-sho.svg)](https://forthebadge.com)

Alice in Wonderland est un projet de commandes permettant d’analyser des livres issus de Project Gutenberg.  
Le projet permet notamment de calculer la diversité lexicale d’un livre, d’extraire les mots-clés principaux par chapitre, d’identifier des entités nommées (personnages et lieux), de générer un résumé extractif et de proposer des livres similaires à partir d’un corpus défini.

## Pour commencer

Ce projet a été conçu comme un outil d’analyse de textes littéraires en Python.  
Il s’appuie sur plusieurs bibliothèques de traitement de texte et sur les ressources de Project Gutenberg.

### Pré-requis

Ce qu’il est requis pour commencer avec ce projet :

- Python 3
- pip
- une connexion Internet pour lire les textes Gutenberg
- le modèle spaCy `en_core_web_lg`
- les stopwords NLTK
- le fichier `pg_catalog.csv` à la racine du projet pour la fonctionnalité `--download_by_author`

### Installation

Les étapes pour installer le programme :

Clonez le dépôt puis placez-vous dans le dossier du projet :

```bash
git clone git@github.com:EpitechBachelorPromo2028/B-AIA-200-STG-2-1-aliceinwonderland-4.git
cd B-AIA-200-STG-2-1-aliceinwonderland-4
```

Créez ensuite un environnement virtuel et activez-le

```bash
python -m venv .venv
source .venv/bin/activate
```

Sous Windows

```bash
.venv\Scripts\activate
```
Installez les dépendances

```bash
pip install -r requirements.txt
```

Installez ensuite le modèle spaCy utilisé pour la détection d’entités 

```bash
python -m spacy download en_core_web_lg
```

Téléchargez enfin les ressources NLTK nécessaires

```bash
python -c "import nltk; nltk.download('stopwords')"
```

Une fois l’installation terminée, vous pouvez lancer les différentes commandes du projet depuis le terminal.

## Démarrage

Le point d’entrée principal du projet est le fichier `bookworm.py`.

Vous pouvez retrouver les pipelines complètes [ici](/docs/)

Exemples d’utilisation :

### `--lexdiv`

Cette fonction sert à calculer la diversité lexicale d’un livre :

```bash
python bookworm.py --lexdiv 11
```

### `--topics`

Cette fonction sert à extraire les mots-clés principaux par chapitre :

```bash
python bookworm.py --topics 11
```

### `--entities`

Cette fonction sert à détecter les personnages et les lieux :

```bash
python bookworm.py --entities 11
```

### `--summarize`

Cette fonction sert à générer un résumé du livre :

```bash
python bookworm.py --summarize 11
```

### `--similar`

Cette fonction sert à trouver les 5 livres les plus similaires dans le corpus :

```bash
python bookworm.py --similar 11
```

### `--card`

Cette fonction sert à renvoyer une "carte" contenant les informations d'un livre du corpus : 

```bash
python bookworm.py --card 11
```


### `--download_by_author "Author"`

Cette fonction sert à télécharger les livres d'un auteur depuis le catalogue fourni :

```bash
python bookworm.py --download_by_author "Lewis Carroll"
```

### `--download_by_author "Author"`

Cette fonction sert à télécharger les livres d'une catégorie depuis le catalogue fourni :

```bash
python bookworm.py --download_by_category ""
```

## Fabriqué avec

Voici les principales technologies et ressources utilisées pour développer ce projet :

* [Python](https://www.python.org/) - Langage principal du projet
* [Requests](https://requests.readthedocs.io/) - Téléchargement des textes depuis Project Gutenberg
* [Pandas](https://pandas.pydata.org/) - Lecture et exploitation du catalogue `pg_catalog.csv`
* [NLTK](https://www.nltk.org/) - Nettoyage lexical et gestion des stopwords
* [spaCy](https://spacy.io/) - Détection d’entités nommées
* [argparse](https://docs.python.org/3/library/argparse.html) - Interface en ligne de commande
* [Project Gutenberg](https://www.gutenberg.org/) - Source des livres analysés

## Auteurs

* **Théo** _alias_ [@theogrd01](https://github.com/theogrd01)

* **Matteo** _alias_ [@FrancoisMatteo](https://github.com/FrancoisMatteo)

* **Mathieu** _alias_ [@MatHel-hub](https://github.com/MatHel-hub)

## License

Ce projet ne dispose pas encore d’une licence définie.