# cleanup.py (Safe, Final Version)
import os
import re

# --- Configuration ---
# You will change this filename for each part you want to clean.
TARGET_FILE = "output/WEB_Enhanced_Part3.md"

# --- Do not change anything below this line ---

print(f"--- Starting cleanup for: {TARGET_FILE} ---")

if not os.path.exists(TARGET_FILE):
    print(f"FATAL ERROR: The file was not found at {TARGET_FILE}")
else:
    with open(TARGET_FILE, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    # --- This is the new, non-destructive cleanup process ---

    # Step 1: Replace opening <book> tags with Markdown headers
    content = re.sub(r'<book id="([A-Z0-9]+)">', r'## \1\n', content)

    # Step 2: Replace opening <chapter> tags with Markdown headers
    content = re.sub(r'<chapter number="(\d+)">', r'\n### Chapter \1\n', content)
    
    # Step 3: Replace <verse> tags with bold numbers
    content = re.sub(r'<verse number="(\d+)">', r'**\1.** ', content)
    
    # Step 4: Remove all other XML tags (like </book>, <w>, </w>, etc.)
    # This is safe and only removes the tags, leaving the text inside untouched.
    content = re.sub(r'</?[^>]+>', '', content)

    # Step 5: Normalize blank lines for clean spacing
    content = re.sub(r'\n{3,}', '\n\n', content)

    # Overwrite the file with the cleaned content
    with open(TARGET_FILE, 'w', encoding='utf-8') as f:
        f.write(content.strip())
        
    print(f"--- Cleanup complete for: {TARGET_FILE} ---")
    print("Check the file to see the results. It should now be clean.")