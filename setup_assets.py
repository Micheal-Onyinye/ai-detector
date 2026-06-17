import spacy
import nltk

def setup():
    print("Downloading spaCy model...")
    try:
        spacy.load("en_core_web_sm")
    except OSError:
        import os
        os.system("python -m spacy download en_core_web_sm")
    
    print("Downloading NLTK data...")
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('averaged_perceptron_tagger')

if __name__ == "__main__":
    setup()
