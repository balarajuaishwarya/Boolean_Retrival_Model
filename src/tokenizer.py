import nltk
from nltk.tokenize import wordpunct_tokenize
from nltk.corpus import stopwords
import string
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet
from typing import List

class Tokenizer:

    def __init__(self):
        # Add these download commands
        nltk.download('stopwords', quiet=True)
        nltk.download('wordnet', quiet=True)
        nltk.download('averaged_perceptron_tagger', quiet=True)
        nltk.download('averaged_perceptron_tagger_eng', quiet=True) # <-- This fixes your error!
        
        self.lemmatizer = WordNetLemmatizer()

    def tokenization(self, text: str) -> List[str]:
        """
        Tokenizes text, converts to lowercase, removes punctuation and stop words.
        """
        combined_text = text.lower()

        tokens = wordpunct_tokenize(combined_text)
        
        stop_words = set(stopwords.words('english'))
        tokens = [t for t in tokens if t not in stop_words]
        
        punct = set(string.punctuation)
        tokens = [t for t in tokens if t not in punct]
        
        return tokens

    def lemmatization(self, tokens: List[str]) -> List[str]:
        """
        Lemmatizes tokens using WordNetLemmatizer, optimized for speed.
        """
        lemmatized_tokens = []
        
        # 1. POS Tag the ENTIRE list of tokens at once (Lightning fast!)
        tagged_tokens = nltk.pos_tag(tokens)
        
        tag_dict = {
            "J": wordnet.ADJ,
            "N": wordnet.NOUN,
            "V": wordnet.VERB,
            "R": wordnet.ADV
        }
        
        # 2. Loop through the already-tagged words
        for word, tag in tagged_tokens:
            pos_letter = tag[0].upper()
            pos = tag_dict.get(pos_letter, wordnet.NOUN)
            
            lemma = self.lemmatizer.lemmatize(word, pos)
            lemmatized_tokens.append(lemma)
            
        return lemmatized_tokens