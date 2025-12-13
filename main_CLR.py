from TextProcessor import process_texts_in_folder
from SearchEngine import (
    tokenize_and_stem_query,
    search_documents,
    positional_index,
    search_phrase,
    fixed_query,
)


def format_results(results, query, tokens_dict):
    print(f"\n results ('{fixed_query(query,Tokens)}'):")
    if results:
        for file in results:
            print(f"find in : {file}")
    else:
        print("not found")


if __name__ == "__main__":

    folder_path = "test"
    Tokens = process_texts_in_folder(folder_path)
    # print(Tokens)
    query = ""
    while query!="stop":
        search_type = input("type of search : word=1 or phrase=2: ")
        if search_type=="1":
            query = input("Enter your query: ")
            results=search_documents(Tokens,positional_index(Tokens), query, "OR")
            format_results(results, query, Tokens)
        elif search_type=="2":
            query = input("Enter your query: ")
            results=search_phrase(Tokens,positional_index(Tokens), query)
            format_results(results, query, Tokens)
        else:
            print("enter intger value only 1 or 2")
            continue