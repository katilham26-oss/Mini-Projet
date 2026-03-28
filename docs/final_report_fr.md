# Rapport Final

## Mini-projet Big Data

### Analyse de donnees web avec Web Scraping, HDFS et MapReduce en Python

## 1. Introduction

Dans le cadre de ce mini-projet Big Data, l'objectif etait de concevoir une petite chaine complete de traitement de donnees, en partant de la collecte d'informations depuis le Web jusqu'a leur analyse distribuee. Le projet devait ainsi combiner trois dimensions importantes du Big Data: l'acquisition de donnees, leur stockage distribue et leur exploitation analytique.

Pour repondre a cet objectif, nous avons developpe une application en Python capable de recuperer automatiquement des informations depuis un site web public, de nettoyer les donnees obtenues, de les organiser pour un stockage dans HDFS, puis d'effectuer des analyses avec le modele MapReduce via Hadoop Streaming.

## 2. Choix de la source de donnees

Le site retenu pour ce projet est `https://books.toscrape.com/`. Ce choix se justifie par plusieurs raisons:

- le site est public et facilement accessible
- les donnees sont structurees et repetitives
- chaque livre dispose de plusieurs attributs exploitables
- il est bien adapte a un exercice pedagogique de web scraping

Les informations extraites pour chaque livre sont les suivantes:

- le titre
- la categorie
- le prix
- la note
- la disponibilite
- le lien vers la page du produit

## 3. Phase de Web Scraping

La phase de collecte a ete realisee en Python en utilisant les bibliotheques `requests` et `BeautifulSoup`.

Le script de scraping parcourt plusieurs pages du catalogue, accede a la page detaillee de chaque livre, puis extrait les champs necessaires. Les donnees brutes sont ensuite sauvegardees dans deux formats:

- un fichier CSV
- un fichier JSON

Cette etape permet de constituer un jeu de donnees initial exploitable dans la suite du pipeline.

Exemples de fichiers generes:

- `data/raw/books_raw.csv`
- `data/raw/books_raw.json`

## 4. Nettoyage et preparation des donnees

Apres la collecte, une seconde etape consiste a nettoyer les donnees. Cette phase est essentielle pour garantir la qualite des traitements ulterieurs.

Le script de nettoyage effectue les operations suivantes:

- suppression des doublons
- normalisation des champs textuels
- conversion du prix dans un format numerique coherent
- standardisation de la disponibilite
- suppression des lignes incompletes

Le resultat final est un fichier propre:

- `data/clean/books_clean.csv`

Ce fichier est celui qui sera utilise pour les traitements analytiques.

## 5. Stockage dans HDFS

Dans le cadre du projet, les donnees ont ete preparees pour etre stockees dans HDFS selon l'arborescence suivante:

```text
/mini_project_bigdata/
|-- raw/
`-- clean/
```

Le dossier `/raw` contient les donnees brutes issues du scraping, tandis que le dossier `/clean` contient les donnees nettoyees.

Les principales commandes HDFS utilisees sont:

- creation des repertoires
- chargement des fichiers
- verification de la presence des fichiers
- affichage d'un extrait du contenu

Exemples:

```bash
hdfs dfs -mkdir -p /mini_project_bigdata/raw
hdfs dfs -mkdir -p /mini_project_bigdata/clean
hdfs dfs -put -f data/raw/books_raw.csv /mini_project_bigdata/raw/
hdfs dfs -put -f data/clean/books_clean.csv /mini_project_bigdata/clean/
hdfs dfs -ls /mini_project_bigdata/clean
hdfs dfs -cat /mini_project_bigdata/clean/books_clean.csv | head
```

## 6. Traitement avec MapReduce

Le traitement distribue a ete realise avec Hadoop Streaming en utilisant des scripts Python `mapper.py` et `reducer.py`.

Deux analyses ont ete mises en place.

### 6.1 Comptage du nombre de livres par categorie

La premiere analyse consiste a compter le nombre de livres presents dans chaque categorie.

Principe:

- le mapper lit chaque ligne du fichier nettoye
- il emet la paire `(categorie, 1)`
- le reducer additionne les occurrences pour chaque categorie

Cette analyse permet d'identifier les categories dominantes dans le jeu de donnees.

### 6.2 Calcul du prix moyen par categorie

La deuxieme analyse consiste a calculer le prix moyen des livres pour chaque categorie.

Principe:

- le mapper emet la paire `(categorie, prix)`
- le reducer additionne les prix et calcule la moyenne pour chaque categorie

Cette analyse permet de comparer le positionnement des categories selon leur niveau de prix.

## 7. Resultats obtenus

Une execution locale sur les donnees collectees a permis d'obtenir des resultats representatifs.

### 7.1 Categories dominantes

Parmi les categories les plus representees dans l'echantillon teste, on retrouve notamment:

- `Poetry`
- `Default`
- `Music`
- `Young Adult`

Cela montre que, dans la portion du site exploree, certaines categories sont davantage presentes que d'autres.

### 7.2 Prix moyens par categorie

Les categories ayant presente les prix moyens les plus eleves dans l'echantillon observe sont notamment:

- `History`
- `Historical Fiction`
- `Sequential Art`

A l'inverse, certaines categories comme `Default` ou `Young Adult` affichent un prix moyen plus faible.

## 8. Interpretation

Les resultats montrent que le traitement distribue permet de degager rapidement des tendances simples mais utiles.

D'une part, l'analyse par categorie met en evidence la repartition des livres dans le catalogue. D'autre part, l'analyse des prix moyens montre qu'il existe des ecarts de positionnement entre les categories.

Ces observations restent toutefois dependantes de la quantite de pages scrapees. Plus le volume collecte est important, plus les resultats seront representatifs.

## 9. Limites du projet

Ce projet presente certaines limites:

- les donnees dependent de la structure actuelle du site web
- une modification du HTML pourrait casser le scraping
- les resultats evoluent selon le nombre de pages collecte
- l'analyse reste relativement simple et descriptive
- l'environnement Hadoop n'a pas ete integre directement dans le code Python mais via Hadoop Streaming

## 10. Ameliorations possibles

Plusieurs ameliorations peuvent etre envisagees:

- scraper l'ensemble du site et non un echantillon limite
- automatiser tout le pipeline dans un seul script
- ajouter une visualisation graphique des resultats
- effectuer une analyse textuelle sur les titres des livres
- planifier des collectes periodiques pour suivre l'evolution des donnees dans le temps

## 11. Conclusion

Ce mini-projet a permis de mettre en pratique plusieurs concepts fondamentaux du Big Data dans une chaine coherente: collecte de donnees web, preparation des donnees, stockage distribue et traitement analytique avec MapReduce.

La solution proposee reste simple, claire et reproductible. Elle repond aux exigences du sujet tout en offrant une base evolutive pour des travaux plus avances autour du traitement distribue de donnees web.
