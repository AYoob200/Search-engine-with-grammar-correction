# Search Engine with Grammar Correction

This project combines classical information retrieval techniques with a grammar-aware preprocessing pipeline. It provides both a command-line interface (main_CLR.py) and a GUI (main_GUI.py) to query the IBM hardware corpus located in the IBM_hradwear directory.

## Features

- Text normalization, tokenization, and optional grammar correction.
- Indexing and ranking utilities for rapid document retrieval.
- Dual interfaces so you can choose between CLI searches or the GUI experience.

## Quick Start

1. Install dependencies listed in requirements.txt (if available) or using your preferred environment setup.
2. Place your document set inside IBM_hradwear (sample corpus already provided).
3. Run the command-line tool:
   ```bash
   python main_CLR.py
   ```
4. Or launch the GUI experience:
   ```bash
   python main_GUI.py
   ```

## Project Structure

- TextProcessor.py: text cleanup, tokenisation, and grammar handling.
- SearchEngine.py: indexing logic and ranking heuristics.
- main_CLR.py / main_GUI.py: entry points for CLI and GUI modes.

## Contributing

Feel free to fork the repository, open issues, or submit pull requests to expand functionality or improve performance.
