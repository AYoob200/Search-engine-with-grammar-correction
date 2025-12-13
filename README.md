# Document Retriever Toolkit

A Python-based information retrieval sandbox featuring text preprocessing, positional indexes, wildcard expansion, and phonetic matching.

## Features

- Automated text ingestion: crawls a folder hierarchy, normalizes tokens, removes stop words, and applies Porter stemming.
- Positional index builder: supports boolean (AND/OR) and phrase queries with position-aware posting lists.
- Wildcard resolution: permuterm index transforms queries containing `*` into concrete terms before matching.
- Phonetic fallback: Soundex index approximates misspellings when a wildcard lookup fails.
- Dual interfaces: command-line workflow (`main_CLR.py`) and Tkinter-based GUI (`main_GUI.py`).

## Quick Start

1. Create/activate a virtual environment (optional but recommended).
2. Install dependencies:
   ```bash
   pip install nltk
   python -m nltk.downloader stopwords punkt
   ```
3. Drop your corpus into the `test/` folder (nested directories allowed).
4. Run the CLI:
   ```bash
   python main_CLR.py
   ```
5. Follow the prompts: choose search mode (`1` for word/boolean, `2` for phrase), then enter queries. Type `stop` at any prompt to exit.

## GUI Workflow

```bash
python main_GUI.py
```

- Click **Build Index** to preprocess documents (default path `IBM_hradwear/`).
- Enter queries, select logic (AND/OR), and trigger **Search Documents** or **Search Phrase**.
- Results and logs appear in the lower pane.

## Project Modules

| Module               | Responsibility                                                    |
| -------------------- | ----------------------------------------------------------------- |
| `TextProcessor.py`   | File crawling, tokenization, cleanup, stop-word removal, stemming |
| `SearchEngine.py`    | Query normalization, positional index, boolean & phrase search    |
| `Permuterm_Index.py` | Permuterm index construction and wildcard expansion               |
| `soundx.py`          | Soundex encoder and phonetic index helpers                        |
| `main_CLR.py`        | CLI application loop                                              |
| `main_GUI.py`        | Tkinter GUI                                                       |

## Tips

- For large datasets, reuse the positional and permuterm indexes instead of rebuilding them per query.
- Soundex output aids in “did you mean” suggestions when exact terms are absent.
- Extend `test/` with additional corpora to experiment with retrieval behavior.
