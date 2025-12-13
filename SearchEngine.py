from pydoc import text
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer
import Permuterm_Index as pi
import soundx as sx
import TextProcessor as tp


def tokenize_and_stem_query(text, tokens_dict):
    text = fixed_query(text, tokens_dict)
    tokens = word_tokenize(text)
    tokens = [token for token in tokens if token.isalnum()]
    tokens = [
        token for token in tokens if token.lower() not in stopwords.words("english")
    ]
    stemmer = PorterStemmer()
    cleaned_tokens = [stemmer.stem(word) for word in tokens]

    return cleaned_tokens


# soundx & permuterm
def fixed_query(text, processed_tokens_dict):
    format_text = []
    soundex_index = sx.build_soundex_index(processed_tokens_dict)
    permuterm_index, _ = pi.build_permuterm_index(processed_tokens_dict)

    for word in text.split():
        _, soundex_matches = sx.search_soundex(soundex_index, word)
        if soundex_matches:
            format_text.append(soundex_matches[0])
            continue

        permuterm_matches = pi.search_permuterm_index_combined(word, permuterm_index)
        if permuterm_matches:
            format_text.append(sorted(permuterm_matches)[0])
            continue

        format_text.append(word)

    return " ".join(format_text)


def positional_index(tokens_dict):

    positional_index = {}

    for file_path, tokens in tokens_dict.items():
        if tokens is None:
            continue

        for position, token in enumerate(tokens):
            if token not in positional_index:
                positional_index[token] = {}

            if file_path not in positional_index[token]:
                positional_index[token][file_path] = []

            positional_index[token][file_path].append(position)

    return positional_index


def search_documents(tokens_dict, positional, query="", logical_operator="AND"):

    if not query or not positional:
        return []
    query_terms = tokenize_and_stem_query(query, tokens_dict)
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


def search_phrase(tokens_dict, positional, query=""):

    if not query or not positional:
        return []

    query_terms = tokenize_and_stem_query(query, tokens_dict)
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


# bad solution
"""def run_search_engine (tokens_dict,query,type_search="word",logical_operator="AND"):
    positional_idx = positional_index(tokens_dict)
    if type_search=="phrase":
        results = search_phrase(tokens_dict,positional_idx, query)
        return results
    else:
        results = search_documents(tokens_dict,positional_idx, query,logical_operator)
        return results"""



