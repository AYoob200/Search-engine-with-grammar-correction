from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

import TextProcessor as tp


def tokenize_and_stem_query(text):
    tokens = word_tokenize(text)
    tokens = [token for token in tokens if token.isalnum()]
    tokens = [
        token for token in tokens if token.lower() not in stopwords.words("english")
    ]
    stemmer = PorterStemmer()
    cleaned_tokens = [stemmer.stem(word) for word in tokens]

    return cleaned_tokens


def positional_index(processed_tokens_dict):

    positional_index = {}

    for file_path, tokens in processed_tokens_dict.items():
        if tokens is None:
            continue

        for position, token in enumerate(tokens):
            if token not in positional_index:
                positional_index[token] = {}

            if file_path not in positional_index[token]:
                positional_index[token][file_path] = []

            positional_index[token][file_path].append(position)

    return positional_index


def search_documents(positional, query="", logical_operator="AND"):

    if not query or not positional:
        return []
    query_terms = tokenize_and_stem_query(query)
    if not query_terms:
        return []
    results_union = set()
    all_doc_sets = []
    for term in query_terms:
        if term in positional:
            all_doc_sets.append(set(positional[term].keys()))
            if logical_operator == "OR":
                results_union.update(all_doc_sets[-1])

        else:
            return []

    if all_doc_sets:
        if logical_operator == "OR":
            results = results_union
        else:
            results = all_doc_sets[0].intersection(*all_doc_sets[1:])
    else:
        results = set()

    return list(results)


def search_phrase(positional, query=""):
    
    if not query or not positional:
        return []

    query_terms = tokenize_and_stem_query(query)
    if len(query_terms) < 2:
        return []

    first_term = query_terms[0]
    if first_term not in positional:
        return []

    candidate_docs = set(positional[first_term].keys())
    for term in query_terms[1:]:
        if term not in positional:
            return []
        candidate_docs &= set(positional[term].keys())

    results = []

    for doc in candidate_docs:
        positions_lists = [positional[term][doc] for term in query_terms]

        for start_pos in positions_lists[0]:

            is_match = all(
                (start_pos + i) in positions_lists[i]
                for i in range(1, len(positions_lists))
            )

            if is_match:
                results.append(doc)
                break

    return results
