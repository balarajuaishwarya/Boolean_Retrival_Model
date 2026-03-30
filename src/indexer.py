from typing import Dict, List
from tokenizer import Tokenizer

class InvertedIndex:
    """Builds and manages the Dictionary and Postings lists."""
    
    def __init__(self):
        self.inverted_index: Dict[str, List[int]] = {}
        self.documents: Dict[int, str] = {}
        self.tokenizer = Tokenizer()

    def build(self, corpus: Dict[int, str]) -> None:
        """Constructs the inverted index from a collection of documents."""
        self.documents = corpus
        
        for doc_id, text in corpus.items():
            tokens = self.tokenizer.tokenization(text)
            lemmas = self.tokenizer.lemmatization(tokens)
            unique_tokens = set(lemmas) # Merge multiple terms in a single doc
            
            for token in unique_tokens:
                if token not in self.inverted_index:
                    self.inverted_index[token] = []
                self.inverted_index[token].append(doc_id)
                
        #IMP: Sort by docID for the merge algorithm
        for token in self.inverted_index:
            self.inverted_index[token].sort()

    def get_postings(self, term: str) -> List[int]:
        """Retrieves the postings list for a given term."""
        return self.inverted_index.get(term, [])
        
    def get_document(self, doc_id: int) -> str:
        """Retrieves the original document text."""
        return self.documents.get(doc_id, "")