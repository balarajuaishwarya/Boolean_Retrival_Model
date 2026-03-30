from data_loader import DataLoader
from indexer import InvertedIndex
from boolean import BooleanRetrievalModel
from tokenizer import Tokenizer

def main():
    loader = DataLoader()
    corpus = loader.load_corpus()
    universe_doc_ids = sorted(list(corpus.keys()))

    index = InvertedIndex()
    index.build(corpus)

    # ---------------------------------------------------------
    # Query: (boundary AND layer) AND NOT turbulence
    # ---------------------------------------------------------
    
    raw_query = "boundary layer turbulence"

    tokenizer = Tokenizer()
    query_tokens = tokenizer.tokenization(raw_query)    
    query_lemmas = tokenizer.lemmatization(query_tokens)

    term_boundary = query_lemmas[0]
    term_layer = query_lemmas[1]
    term_turbulence = query_lemmas[2]
    
    # Retrieve postings lists for each term from the index
    postings_boundary = index.get_postings(term_boundary)
    postings_layer = index.get_postings(term_layer)
    postings_turbulence = index.get_postings(term_turbulence)

    # Operation 1: boundary AND layer
    and_result = BooleanRetrievalModel.and_operation(postings_boundary, postings_layer)

    # Operation 2: NOT turbulence
    not_turbulence_result = BooleanRetrievalModel.not_operation(postings_turbulence, universe_doc_ids)
    
    # Operation 3: (boundary AND layer) intersect with (NOT turbulence)
    final_result = BooleanRetrievalModel.and_operation(and_result, not_turbulence_result)
    
    # Display a preview of the first 3 matching documents
    for doc_id in final_result[:3]:
        doc_text = index.get_document(doc_id)
        preview = doc_text[:150] + "..." if len(doc_text) > 150 else doc_text
        print(f"Doc ID {doc_id}:\n{preview}\n")

if __name__ == "__main__":
    main()