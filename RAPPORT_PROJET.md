# Rapport synthétique — Student Insights

## Problématique
Comment explorer les habitudes d'étude et les résultats scolaires afin d'identifier des profils d'étudiants similaires ?

## Objectif
Appliquer un algorithme de Data Mining non supervisé (K-Means) pour découvrir des groupes d'étudiants à partir de variables scolaires et de résultats.

## Données
Le dataset UCI Student Performance décrit les résultats d'élèves de deux établissements secondaires portugais. Il contient notamment l'âge, le temps d'étude hebdomadaire, les absences, les échecs antérieurs et les notes G1, G2 et G3.

## Prétraitement
Les variables numériques retenues sont converties en valeurs numériques, les valeurs manquantes éventuelles sont remplacées par la médiane, puis les variables sont standardisées avec StandardScaler.

## Modélisation
K-Means est appliqué avec k configurable. Le projet compare plusieurs valeurs de k à l'aide de l'inertie et du score de silhouette. L'application utilise k=3 par défaut pour faciliter l'interprétation.

## Résultats
Les valeurs exactes (effectifs et moyennes par cluster, inertie et silhouette) sont calculées à l'exécution et affichées dans le tableau de bord. Il ne faut pas inventer ces résultats : insérer ici les valeurs réellement obtenues après exécution.

## Conclusion
Le clustering permet de résumer les ressemblances entre profils d'étudiants et de visualiser les différences de résultats et d'habitudes. Les groupes dépendent des variables retenues et ne prouvent aucune causalité. Ils peuvent servir de support à une réflexion pédagogique, sans automatiser les décisions concernant les étudiants.
