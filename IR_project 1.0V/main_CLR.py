from TextProcessor import process_texts_in_folder
from SearchEngine import search_documents,search_phrase ,positional_index
def format_results(results, query):
    print(f"\n results ('{query}'):")
    if results:
        for file in results:
            print(f"find in : {file}")
    else:
        print("not found")

if __name__ == "__main__":

    folder_path = "IBM_hradwear"
    Tokens=process_texts_in_folder(folder_path)
    positional_idx = positional_index(Tokens)

    query = input("Enter your query: ")
    
    results = search_documents(positional_idx, query,"OR")
    format_results(results, query)
    phrase_results = search_phrase(positional_idx, query)
    format_results(phrase_results, query)