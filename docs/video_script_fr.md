# Script Video 2 Minutes

## Version orale simple

Bonjour, dans ce mini-projet Big Data, j'ai realise une chaine complete de traitement de donnees web en utilisant Python, HDFS et MapReduce.

J'ai choisi le site public `books.toscrape.com`, qui contient des informations structurees sur des livres. L'idee etait de recuperer automatiquement plusieurs donnees comme le titre, la categorie, le prix, la note, la disponibilite et le lien du produit.

Pour cela, j'ai developpe un script de web scraping avec `requests` et `BeautifulSoup`. Les donnees brutes sont ensuite enregistrees dans des fichiers CSV et JSON.

Apres la collecte, j'ai ajoute une phase de nettoyage pour supprimer les doublons, normaliser les champs textuels et generer un fichier propre qui sera utilise pour l'analyse.

Ensuite, les fichiers sont prepares pour etre stockes dans HDFS dans deux dossiers: `raw` pour les donnees brutes et `clean` pour les donnees nettoyees.

Pour l'analyse distribuee, j'ai utilise Hadoop Streaming avec deux traitements MapReduce en Python. Le premier calcule le nombre de livres par categorie, et le second calcule le prix moyen par categorie.

Les resultats obtenus permettent d'identifier les categories les plus representees ainsi que celles dont les livres sont les plus chers en moyenne.

Ce projet montre donc une architecture Big Data simple mais complete, allant de la collecte des donnees jusqu'a leur valorisation analytique.

Merci pour votre attention.

## Version avec timing

### 0s - 20s

Bonjour, dans ce mini-projet Big Data, j'ai realise une chaine complete de traitement de donnees web avec Python, HDFS et MapReduce.

### 20s - 45s

J'ai choisi le site `books.toscrape.com`, qui contient des donnees repetitives sur des livres. J'ai extrait automatiquement le titre, la categorie, le prix, la note, la disponibilite et le lien.

### 45s - 70s

Le scraping a ete developpe avec `requests` et `BeautifulSoup`, puis les donnees brutes ont ete sauvegardees en CSV et JSON.

### 70s - 95s

Ensuite, j'ai nettoye les donnees pour supprimer les doublons et normaliser les valeurs avant de stocker les fichiers dans HDFS, dans les dossiers `raw` et `clean`.

### 95s - 120s

Enfin, j'ai realise deux analyses MapReduce avec Hadoop Streaming: le comptage du nombre de livres par categorie et le calcul du prix moyen par categorie. Ce projet montre donc un pipeline Big Data simple, clair et fonctionnel.

## Mini plan PPT de 5 slides

### Slide 1

Titre du projet:

Analyse de donnees web avec Web Scraping, HDFS et MapReduce en Python

### Slide 2

Objectif:

- collecter des donnees depuis le Web
- stocker les donnees dans HDFS
- analyser les donnees avec MapReduce

### Slide 3

Technologies:

- Python
- requests
- BeautifulSoup
- HDFS
- Hadoop Streaming

### Slide 4

Analyses:

- nombre de livres par categorie
- prix moyen par categorie

### Slide 5

Conclusion:

- pipeline complet
- donnees propres
- traitement distribue simple et efficace
