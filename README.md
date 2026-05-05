# Alice in Wonderland

[![forthebadge](http://forthebadge.com/badges/built-with-swag.svg)](https://forthebadge.com) [![forthebadge](http://forthebadge.com/badges/certified-snoop-lion.svg)](https://forthebadge.com)  [![forthebadge](http://forthebadge.com/badges/fo-sho.svg)](https://forthebadge.com)

Alice in Wonderland is a command-line project designed to analyze books from Project Gutenberg.  
The project allows you to compute the lexical diversity of a book, extract key topics per chapter, identify named entities (characters and locations), generate an extractive summary, and suggest similar books from a defined corpus.

## Getting Started

This project was designed as a literary text analysis tool in Python.  
It relies on several natural language processing libraries and Project Gutenberg resources.

### Prerequisites

Requirements to get started with this project:

- Python 3  
- pip  
- An Internet connection to fetch Gutenberg texts  
- The spaCy model en_core_web_lg  
- NLTK stopwords  
- The pg_catalog.csv file at the root of the project for the --download_by_author feature  

### Installation

Steps to install the program:

Clone the repository and navigate into the project folder:

bash git clone git@github.com:EpitechBachelorPromo2028/B-AIA-200-STG-2-1-aliceinwonderland-4.git cd B-AIA-200-STG-2-1-aliceinwonderland-4 

Create and activate a virtual environment:

bash python -m venv .venv source .venv/bin/activate 

On Windows:

bash .venv\Scripts\activate 

Install dependencies:

bash pip install -r requirements.txt 

Install the spaCy model used for entity recognition:

bash python -m spacy download en_core_web_lg 

Download the required NLTK resources:

bash python -c "import nltk; nltk.download('stopwords')" 

Once installation is complete, you can run the different project commands from your terminal.

## Usage

The main entry point of the project is the bookworm.py file.

You can find the full pipelines here

Examples:

### --lexdiv

This command computes the lexical diversity of a book:

bash python bookworm.py --lexdiv 11 

### --topics

This command extracts the main keywords per chapter:

bash python bookworm.py --topics 11 

### --entities

This command detects characters and locations:

bash python bookworm.py --entities 11 

### --summarize

This command generates a summary of the book:

bash python bookworm.py --summarize 11 

### --similar

This command finds the 5 most similar books in the corpus:

bash python bookworm.py --similar 11 

### --card

This command returns a "card" containing information about a book from the corpus:

bash python bookworm.py --card 11 

### --download_by_author "Author"

This command downloads books by a given author from the catalog:

bash python bookworm.py --download_by_author "Lewis Carroll" 

### --download_by_category ""

This command downloads books from a specific category in the catalog:

bash python bookworm.py --download_by_category "" 

## Built With

Main technologies and resources used to develop this project:

- Python – Main programming language  
- Requests – Downloading texts from Project Gutenberg  
- Pandas – Reading and processing pg_catalog.csv  
- NLTK – Text cleaning and stopword management  
- spaCy – Named entity recognition  
- argparse – Command-line interface  
- Project Gutenberg – Source of analyzed books  

## Authors

- Théo – @theogrd01  
- Matteo – @FrancoisMatteo  
- Mathieu – @MatHel-hub  

Project completed on March 16, 2026.

## License

This project does not yet have a defined license.
