# Pipeline de `--similar`

```mermaid
flowchart TD
    A[Entrée : book_id] --> B[Vérifier que le livre est dans le corpus]
    B --> C[Pour chaque livre du corpus : lire et nettoyer le texte]
    C --> D[Tokeniser et filtrer les mots]
    D --> E[Garder les mots assez fréquents dans chaque livre]
    E --> F[Construire le corpus de mots]
    F --> G[Supprimer les mots trop rares ou trop fréquents dans le corpus]
    G --> H[Calculer l'IDF du corpus]
    H --> I[Calculer le vecteur TF-IDF de chaque livre]
    I --> J[Extraire le vecteur du livre cible]
    J --> K[Comparer le livre cible aux autres avec la similarité cosinus]
    K --> L[Ajouter un bonus si la catégorie est la même]
    L --> M[Trier les scores]
    M --> N[Retourner les 5 livres les plus similaires]
```