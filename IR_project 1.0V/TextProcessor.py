import nltk
from nltk.stem import PorterStemmer
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
import os

nltk.download("stopwords", quiet=True)
nltk.download("punkt", quiet=True)


def Text_extraction(folder_path):
    

    try:
        if not os.path.isdir(folder_path):
            return {}
    except Exception:
        return {}

    files_text = {}

    for dirpath, dirnames, filenames in os.walk(folder_path):

        for file_name in filenames:

            full_path = os.path.join(dirpath, file_name)

            if os.path.isfile(full_path):

                files_text[full_path] = None

                try:
                    with open(
                        full_path, "r", encoding="utf-8", errors="ignore"
                    ) as file:
                        text = file.read()

                        files_text[full_path] = text

                except IOError:
                    continue

    return files_text


def tokenize_texts_in_dict(texts_dict):
    
    tokenized_dict = {}

    for file_path, text in texts_dict.items():
        if text is None:
            tokenized_dict[file_path] = None
            continue

        tokenize = word_tokenize(text)
        tokens = [token.lower() for token in tokenize if token.isalnum()]

        tokenized_dict[file_path] = tokens

    return tokenized_dict


def stem_tokens(tokens_dict):

    stemmer = PorterStemmer()

    for file_path, token_list in tokens_dict.items():
        if token_list is None:
            continue

        stemmed_tokens = [stemmer.stem(word) for word in token_list]

        tokens_dict[file_path] = stemmed_tokens

    return tokens_dict


def stopword_removal_for_files(tokens_dict, stop_words_list=stopwords.words("english")):

    filtered_dict = {}
    stop_words_set = set(stop_words_list)

    for file_path, token_list in tokens_dict.items():
        if token_list is None:
            filtered_dict[file_path] = None
            continue

        filtered_tokens = [
            token for token in token_list if token.lower() not in stop_words_set
        ]
        filtered_dict[file_path] = filtered_tokens

    return filtered_dict


def filter_and_lowercase_tokens(tokens_dict):

    cleaned_dict = {}
    for file_path, token_list in tokens_dict.items():
        if token_list is None:
            cleaned_dict[file_path] = None
            continue

        cleaned_tokens = [token.lower() for token in token_list if token.isalpha()]
        cleaned_dict[file_path] = cleaned_tokens

    return cleaned_dict

def process_texts_in_folder(folder_path):
    texts = Text_extraction(folder_path)
    tokenized_texts = tokenize_texts_in_dict(texts)
    cleaned_tokens = filter_and_lowercase_tokens(tokenized_texts)
    no_stopword_tokens = stopword_removal_for_files(cleaned_tokens)
    stemmed_tokens = stem_tokens(no_stopword_tokens)
    return stemmed_tokens