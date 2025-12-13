import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog

# Update Imports to match the required structure
try:
    from TextProcessor import process_texts_in_folder
    from SearchEngine import (
        tokenize_and_stem_query,  # New import
        search_documents,
        positional_index,
        search_phrase,
        fixed_query,  # New import
    )
except ImportError as e:
    print(f"Error importing search modules: {e}. Using dummy functions.")

    # Dummy functions for graceful failure
    def process_texts_in_folder(path): return {}
    def tokenize_and_stem_query(query): return []
    def positional_index(tokens): return {}
    def search_documents(tokens, idx, query, type): return []
    def search_phrase(tokens, idx, query): return []
    def fixed_query(query, tokens): return f"'{query}' (fixed query N/A)" # Placeholder for fixed_query

# Global state to store processed data
TOKENS = {}
POSITIONAL_IDX = {}


def format_results(results, query, tokens_dict, search_type):
    """Formats the results for display in the text area, using fixed_query."""
    
    # Use fixed_query from the updated SearchEngine import
    formatted_query = fixed_query(query, tokens_dict)
    
    output = f"\n=== {search_type} Results for Query ({formatted_query}): ===\n"
    if results:
        for file in results:
            output += f"find in : {file}\n" # Changed "Found in:" to "find in :" to match the required output
    else:
        output += "not found\n" # Changed "No results found." to "not found"
    output += "=" * 50 + "\n"
    return output


def build_index():
    """Processes texts in the specified folder and builds the positional index."""
    global TOKENS, POSITIONAL_IDX
    folder_path = entry_folder_path.get().strip()

    if not folder_path:
        messagebox.showerror("Error", "Please enter or select a folder path first.")
        return

    text_results.delete(1.0, tk.END)
    text_results.insert(tk.END, f"Processing folder: '{folder_path}'...\n")

    try:
        # Step 1: Process texts
        TOKENS = process_texts_in_folder(folder_path)
        text_results.insert(tk.END, "Text processing complete. Building index...\n")

        # Step 2: Build positional index
        POSITIONAL_IDX = positional_index(TOKENS)
        indexed_files = {path for path, tokens in TOKENS.items() if tokens}

        # Check if index was successfully built
        if POSITIONAL_IDX:
            text_results.insert(
                tk.END,
                f"Index built successfully with {len(POSITIONAL_IDX)} unique terms across {len(indexed_files)} files.\n\n",
            )
            # Enable search components
            entry_query.config(state=tk.NORMAL)
            button_search_doc.config(state=tk.NORMAL)
            button_search_phrase.config(state=tk.NORMAL)
            combobox_search_type.config(state=tk.NORMAL)
        else:
            text_results.insert(
                tk.END, "Warning: Index is empty. Check folder path and files.\n\n"
            )
            # Disable search components
            entry_query.config(state=tk.DISABLED)
            button_search_doc.config(state=tk.DISABLED)
            button_search_phrase.config(state=tk.DISABLED)
            combobox_search_type.config(state=tk.DISABLED)

    except Exception as e:
        messagebox.showerror("Error", f"Failed to build index: {e}")
        text_results.insert(tk.END, f"Error: {e}\n\n")


def browse_folder():
    """Opens a dialog to select a folder."""
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        entry_folder_path.delete(0, tk.END)
        entry_folder_path.insert(0, folder_selected)


def perform_document_search():
    """Performs document search (AND/OR)."""
    query = entry_query.get().strip()
    search_type = search_type_var.get()

    if not POSITIONAL_IDX or not TOKENS:
        messagebox.showerror("Error", "Index not built. Please build the index first.")
        return
    if not query:
        messagebox.showerror("Error", "Please enter a search query.")
        return

    text_results.insert(
        tk.END, f"Searching documents for: '{query}' with logic '{search_type}'...\n"
    )

    try:
        # 1. Document Search (Note: The function signature is assumed to be updated to search_documents(Tokens, POSITIONAL_IDX, query, search_type))
        doc_results = search_documents(TOKENS, POSITIONAL_IDX, query, search_type) 
        doc_output = format_results(
            doc_results, query, TOKENS, f"Document Search ({search_type})"
        )
        text_results.insert(tk.END, doc_output)
    except Exception as e:
        messagebox.showerror("Error", f"Search failed: {e}")
        text_results.insert(tk.END, f"Error during search: {e}\n\n")


def perform_phrase_search():
    """Performs phrase search."""
    query = entry_query.get().strip()

    if not POSITIONAL_IDX or not TOKENS:
        messagebox.showerror("Error", "Index not built. Please build the index first.")
        return
    if not query:
        messagebox.showerror("Error", "Please enter a search query.")
        return

    text_results.insert(tk.END, f"Searching phrase for: '{query}'...\n")

    try:
        # 2. Phrase Search (Note: The function signature is assumed to be updated to search_phrase(Tokens, POSITIONAL_IDX, query))
        phrase_results = search_phrase(TOKENS, POSITIONAL_IDX, query)
        phrase_output = format_results(phrase_results, query, TOKENS, "Phrase Search")
        text_results.insert(tk.END, phrase_output)
    except Exception as e:
        messagebox.showerror("Error", f"Phrase search failed: {e}")
        text_results.insert(tk.END, f"Error during phrase search: {e}\n\n")


## 🎨 Building the Tkinter GUI (Design Maintained)

# Create the main window
root = tk.Tk()
root.title("Document Search Engine")
root.geometry("800x700")

# --- Main Frame ---
main_frame = tk.Frame(root, padx=10, pady=10)
main_frame.pack(fill=tk.BOTH, expand=True)

# --- 1. Indexing Section ---
indexing_frame = tk.LabelFrame(main_frame, text="1. Index Setup", padx=10, pady=10)
indexing_frame.pack(fill=tk.X, pady=10)

label_folder_path = tk.Label(
    indexing_frame, text="Folder Path:", font=("Arial", 10, "bold")
)
label_folder_path.pack(side=tk.LEFT, padx=(0, 5))

entry_folder_path = tk.Entry(indexing_frame, width=50, font=("Arial", 10))
entry_folder_path.insert(0, "test")  # Default folder path
entry_folder_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))

button_browse = tk.Button(indexing_frame, text="Browse", command=browse_folder)
button_browse.pack(side=tk.LEFT, padx=(0, 5))

button_build_index = tk.Button(
    indexing_frame,
    text="Build Index",
    command=build_index,
    bg="#2196F3",
    fg="white",
    font=("Arial", 10, "bold"),
)
button_build_index.pack(side=tk.LEFT)

# --- 2. Query Section ---
query_frame = tk.LabelFrame(main_frame, text="2. Search Query", padx=10, pady=10)
query_frame.pack(fill=tk.X, pady=10)

label_query = tk.Label(query_frame, text="Enter Query:", font=("Arial", 10, "bold"))
label_query.pack(pady=(0, 5), anchor="w")

entry_query = tk.Entry(
    query_frame, width=70, font=("Arial", 11), state=tk.DISABLED
)  # Start disabled
entry_query.pack(pady=5, fill=tk.X)

# --- 3. Search Controls ---
controls_frame = tk.Frame(query_frame)
controls_frame.pack(fill=tk.X, pady=5)

# Document Search Controls
label_search_type = tk.Label(controls_frame, text="Document Logic:", font=("Arial", 10))
label_search_type.pack(side=tk.LEFT, padx=(0, 5))

search_type_var = tk.StringVar(root)
search_type_var.set("OR")  # Default value

search_options = ["OR", "AND"]
combobox_search_type = tk.OptionMenu(controls_frame, search_type_var, *search_options)
combobox_search_type.config(width=5, state=tk.DISABLED)  # Start disabled
combobox_search_type.pack(side=tk.LEFT, padx=(0, 15))

button_search_doc = tk.Button(
    controls_frame,
    text="Search Documents",
    command=perform_document_search,
    font=("Arial", 10, "bold"),
    bg="#4CAF50",
    fg="white",
    state=tk.DISABLED,
)  # Start disabled
button_search_doc.pack(side=tk.LEFT, padx=(0, 15))

# Phrase Search Control
button_search_phrase = tk.Button(
    controls_frame,
    text="Search Phrase",
    command=perform_phrase_search,
    font=("Arial", 10, "bold"),
    bg="#FF9800",
    fg="white",
    state=tk.DISABLED,
)  # Start disabled
button_search_phrase.pack(side=tk.LEFT)


# --- 4. Results Display Section ---
label_results = tk.Label(
    main_frame, text="4. Results and Logs:", font=("Arial", 12, "bold")
)
label_results.pack(pady=(10, 5), anchor="w")

# Use ScrolledText for scrollable results display
text_results = scrolledtext.ScrolledText(
    main_frame, width=70, height=20, wrap=tk.WORD, font=("Consolas", 10), bg="#F0F0F0"
)
text_results.pack(fill=tk.BOTH, expand=True)

# Run the Tkinter main loop
root.mainloop()
