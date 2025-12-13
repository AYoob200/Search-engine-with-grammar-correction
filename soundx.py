LETTER_TO_DIGIT = {
    "B": "1",
    "F": "1",
    "P": "1",
    "V": "1",
    "C": "2",
    "G": "2",
    "J": "2",
    "K": "2",
    "Q": "2",
    "S": "2",
    "X": "2",
    "Z": "2",
    "D": "3",
    "T": "3",
    "L": "4",
    "M": "5",
    "N": "5",
    "R": "6",
}


def soundex(word: str) -> str:
    """Computes the Soundex code for a given word."""
    if not word:
        return ""

    upper_word = word.upper()
    first_letter = upper_word[0]
    digits = []

    # Map remaining letters to digits, avoiding duplicates/zeros
    for char in upper_word[1:]:
        digit = LETTER_TO_DIGIT.get(char, "0")
        if not digits or digit != digits[-1]:
            digits.append(digit)

    # Filter out '0' (vowels/silent letters)
    filtered_digits = [digit for digit in digits if digit != "0"]
    
    # Combine first letter and digits, limit to 4 chars
    code = (first_letter + "".join(filtered_digits))[:4]
    
    # Pad with '0' to ensure length 4
    return code.ljust(4, "0")


def build_soundex_index(data_dict: dict) -> dict:
    """
    Builds a Soundex index from a dictionary where values are lists of tokens.
    
    Input: {key: [token1, token2, ...]}
    Output: {soundex_code: {token1, token2, ...}}
    """
    index = {}
    
    # Iterate over the lists of tokens in the dictionary values
    for tokens_list in data_dict.values():
        if not tokens_list:
            continue
        for token in tokens_list:
            code = soundex(token)
            if not code:
                continue
            # Add token to the set associated with its Soundex code
            index.setdefault(code, set()).add(token)
    return index


def search_soundex(index: dict, term: str):
    """
    Searches the index for terms matching the Soundex code of the given term.
    """
    code = soundex(term)
    # Return the code and sorted list of matching tokens
    return code, sorted(index.get(code, set()))
# --- Example Usage ---
if __name__ == "__main__":
    print("Soundex module loaded.")
    sample_index = build_soundex_index({
        "doc1": ["example", "samples", "simple"],
        "doc2": ["exemplary", "temple", "sample"],
    })
    print("Soundex Index:", sample_index)
    code, matches = search_soundex(sample_index, "example")
    print(f"Search for 'example': Soundex Code = {code}, Matches = {matches}")