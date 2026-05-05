# Pipeline de `--topics`

```mermaid
flowchart TD
    A[Entrée : book_id] --> B[Lire le texte avec get_book_text]
    B --> C[Nettoyer le texte Gutenberg]
    C --> D[Découper le livre en chapitres]
    D --> E[Pour chaque chapitre : mettre en minuscules]
    E --> F[Supprimer ponctuation, stopwords et nombres]
    F --> G[Compter les occurrences des mots]
    G --> H[Extraire les 10 mots les plus fréquents]
    H --> I[Associer les mots-clés au numéro du chapitre]
    I --> J[Retourner le dictionnaire des topics]
```