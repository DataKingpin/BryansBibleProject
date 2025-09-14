# scripts/add_citations.py
import os
import re

# --- Configuration ---
# This script will automatically process all three of your final files.
OUTPUT_DIR = "output"
FILES_TO_PROCESS = [
    "WEB_Enhanced_Part1.md",
    "WEB_Enhanced_Part2.md",
    "WEB_Enhanced_Part3.md"
]

# --- Do not change anything below this line ---

print("--- Starting Citation Adder ---")

for filename in FILES_TO_PROCESS:
    filepath = os.path.join(OUTPUT_DIR, filename)
    
    if not os.path.exists(filepath):
        print(f"Warning: Could not find file {filename}. Skipping.")
        continue

    print(f"Processing: {filename}...")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    updated_lines = []
    current_book = ""
    current_chapter = ""

    for line in lines:
        # Check for book headers
        book_match = re.match(r'^##\s+([A-Z0-9]+)', line)
        if book_match:
            current_book = book_match.group(1)
        
        # Check for chapter headers
        chapter_match = re.match(r'^###\s+Chapter\s+(\d+)', line)
        if chapter_match:
            current_chapter = chapter_match.group(1)
            
        # Check for verse lines
        verse_match = re.match(r'^\*\*\d+\.\*\*', line)
        if verse_match and current_book and current_chapter:
            verse_num_match = re.match(r'^\*\*(\d+)\.\*\*', line)
            if verse_num_match:
                verse_num = verse_num_match.group(1)
                citation_id = f"`[{current_book}.{current_chapter}.{verse_num}]`"
                # Add the citation to the end of the line, stripping any old newline characters
                updated_lines.append(line.strip() + f" {citation_id}\n")
                continue # Move to the next line
        
        # If it's not a verse line, add it as is
        updated_lines.append(line)

    # Write the updated content back to the file
    with open(filepath, 'w', encoding='utf-8') as f:
        f.writelines(updated_lines)
        
    print(f"  -> Finished adding citations to {filename}.")

print("\n--- Process complete. Your files are now fully enhanced. ---")