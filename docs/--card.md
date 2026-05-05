# Pipeline de `--card`

```mermaid
flowchart TD
    A[Entrée : book_id] --> B[Lire le texte du livre]
    B --> C[Calculer les métriques de diversité lexicale]
    C --> D[Extraire les topics principaux]
    D --> E[Détecter les personnages et les lieux]
    E --> F[Générer un résumé extractif]
    F --> G[Calculer les livres similaires]
    G --> H[Assembler toutes les informations]
    H --> I[Construire la fiche complète du livre]
    I --> J[Retourner la book card]
```