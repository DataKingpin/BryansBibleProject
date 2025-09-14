# Enhanced Bible for NotebookLM

## 📖 Project Overview

This repository contains the scripts and configuration to build a complete, queryable version of the World English Bible (WEB). The final output is specifically formatted for deep analysis in Google's NotebookLM and other AI platforms.

The main script (`scripts/enhanced_bible_processor.py`) automates the entire process, creating three final Markdown files in the `output` folder.

## 💡 Project Dedication

This project is lovingly dedicated to my beautiful daughters. My love for you is the reason behind all that I do.

My deepest prayer is that you will grow to know and follow God, and that His Word becomes a guiding light in your lives. I created this tool to help make the scriptures more accessible and explorable for you. May it be a resource that helps you on your journey of faith.

I love you very much.

## ✨ Features of the Output

- **Complete Text:** The full text of the World English Bible.
- **Verse-Level Citations:** Every verse is tagged with a unique, machine-readable ID (e.g., `[GEN.1.1]`) for high-precision queries.
- **Clean Markdown:** Structured for readability and easy parsing by AI.
- **Fully Reproducible:** Anyone can re-run the main script to regenerate the files from the source data.

## 🚀 How to Use the Final Files

The final, pre-processed files are located in the `output/` directory of this repository.

1.  **Download the Files:** Get the three Markdown files from the `output` folder:
    *   `WEB_Enhanced_Part1.md` (Genesis - Psalms)
    *   `WEB_Enhanced_Part2.md` (Proverbs - Malachi)
    *   `WEB_Enhanced_Part3.md` (The New Testament)

2.  **Upload to NotebookLM:** Go to [notebooklm.google.com](https://notebooklm.google.com), create a new notebook, and upload the three `.md` files as sources.

3.  **Start Your Study:** You can now query your enhanced Bible using natural language ("show me John 3:16") or the specific citation IDs ("find `JHN.3.16`").

## 🛠️ How to Rebuild the Project from Scratch

To regenerate the files yourself, follow these steps:

1.  **Clone the Repository:**
    ```bash
    git clone <your-repo-url>
    cd <your-repo-name>
    ```

2.  **Set Up the Environment:**
    *   Create a Python virtual environment: `python -m venv venv`
    *   Activate it: `.\venv\Scripts\Activate.ps1` (Windows) or `source venv/bin/activate` (Mac/Linux).
    *   Install the required packages: `pip install -r requirements.txt`

3.  **Run the Processor:**
    *   Execute the main script from the project's root directory:
        ```bash
        python scripts/enhanced_bible_processor.py
        ```

The script will create the `data/` and `output/` folders locally and generate the final files. (Note: The `.gitignore` file will prevent these folders from being tracked by Git).

---

## 🧰 Utility Scripts

The `scripts/utils/` directory contains helper scripts that were used for manual processing and development. These are not needed for the main build process but are kept for reference.

-   `cleanup.py`: A script to format a manually pasted block of raw XML text into clean Markdown.
-   `add_citations.py`: A script to add the final `[BOOK.CHAPTER.VERSE]` citations to an already cleaned Markdown file.