# Pipeline de `--download_by_author "Category"`

```mermaid
flowchart TD
    A[Entrée : nom de la catégorie] --> B[Lire le fichier pg_catalog.csv]
    B --> C[Filtrer les lignes correspondant à la catégorie]
    C --> D[Extraire les identifiants des livres]
    D --> E[Construire les URL Gutenberg]
    E --> F[Télécharger les textes correspondants]
    F --> G[Sauvegarder les livres localement]
    G --> H[Retourner la liste des livres téléchargés]
```