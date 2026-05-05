# Pipeline de `--summarize`

```mermaid
flowchart TD
    A[Entrée : book_id] --> B[Lire le texte avec get_book_text]
    B --> C[Nettoyer le texte Gutenberg]
    C --> D[Découper le texte en phrases]
    D --> E[Garder les 120 premières phrases]
    E --> F[Tokeniser les mots]
    F --> G[Retirer les stopwords et mots trop courts]
    G --> H[Calculer la fréquence des mots]
    H --> I[Filtrer les phrases non pertinentes]
    I --> J[Calculer un score pour chaque phrase]
    J --> K[Sélectionner les 4 meilleures phrases]
    K --> L[Remettre les phrases dans l'ordre]
    L --> M[Retourner le résumé final]
```