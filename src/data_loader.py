from typing import Dict
import os
from bs4 import BeautifulSoup

class DataLoader:
    """Fetches and formats the dataset."""

    def __init__(self):
        self.DATA_PATH = os.path.expanduser('~/Documents/My_Projects/Boolean_Retrival_Model/Cranfield')
        self.docs = {}
    
    def load_document(self, filename: str) -> Dict[int, str]:
        """
        Loads the document into a dictionary.
        Returns: {doc_id: document_text}
        """
        
        file_path = os.path.join(self.DATA_PATH, filename)

        with open(file_path, 'r', encoding='utf-8') as f:
            # Use BeautifulSoup to parse SGML
            soup = BeautifulSoup(f.read(), 'html.parser')
        
            title_content = soup.find('title').get_text() if soup.find('title') else ""
            text_content = soup.find('text').get_text() if soup.find('text') else ""

            doc_id = int(soup.find('docno').get_text().strip())
            combined_text = (title_content + " " + text_content)
            self.docs[doc_id] = combined_text
        return self.docs
    
    def load_corpus(self) -> Dict[int, str]:
        """
        Loads all documents in the dataset.
        Returns: {doc_id: document_text}
        """
        for filename in os.listdir(self.DATA_PATH):
            self.load_document(filename)
        return self.docs