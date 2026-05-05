# Pipeline de `--entities`

```mermaid
flowchart TD
    A[Entrée : book_id] --> B[Lire le texte avec get_book_text]
    B --> C[Passer le texte dans spaCy]
    C --> D[Extraire les entités nommées]
    D --> E[Filtrer les faux positifs liés à Gutenberg]
    E --> F[Ignorer les valeurs trop courtes ou mal formées]
    F --> G[Classer les PERSON dans characters]
    G --> H[Classer les GPE et LOC dans locations]
    H --> I[Supprimer les doublons]
    I --> J[Retourner characters et locations]
```