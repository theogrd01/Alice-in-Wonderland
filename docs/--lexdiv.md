# Pipeline de `--lexdiv`

```mermaid
flowchart TD
    A[Entrée : book_id] --> B[Lire le texte avec get_book_text]
    B --> C[Nettoyer le texte : minuscules et suppression de la ponctuation]
    C --> D[Découper le texte en mots]
    D --> E[Compter les occurrences avec Counter]
    E --> F[Calculer TOK : nombre total de mots]
    F --> G[Calculer TYP : nombre de mots distincts]
    G --> H[Calculer HAP : mots présents une seule fois]
    H --> I[Calculer TTR, MWL et MWF]
    I --> J[Retourner les métriques lexicales]
```