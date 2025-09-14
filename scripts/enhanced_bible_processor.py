# scripts/enhanced_bible_processor.py
import os
import requests
import zipfile
import json
from lxml import etree
from config import (
    DATA_DIR, OUTPUT_DIR, BIBLE_URL, ZIP_FILE_PATH, BIBLE_BOOKS, BOOK_SPLITS,
    CITATION_INDEX_PATH, FOOTNOTES_INDEX_PATH, CROSSREFS_INDEX_PATH
)

def setup_directories():
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

def download_and_unzip_bible():
    if not os.path.exists(ZIP_FILE_PATH):
        print(f"Downloading Bible from {BIBLE_URL}...")
        try:
            response = requests.get(BIBLE_URL, stream=True)
            response.raise_for_status()
            with open(ZIP_FILE_PATH, "wb") as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            print("Download complete.")
        except requests.exceptions.RequestException as e:
            print(f"Error downloading the file: {e}")
            exit()
    print(f"Unzipping {os.path.basename(ZIP_FILE_PATH)}...")
    with zipfile.ZipFile(ZIP_FILE_PATH, 'r') as zip_ref:
        zip_ref.extractall(DATA_DIR)
    print("Unzip complete.")

def find_main_usfx_file():
    for filename in os.listdir(DATA_DIR):
        if filename.endswith('_usfx.xml'):
            return os.path.join(DATA_DIR, filename)
    return None

def process_bible():
    setup_directories()
    download_and_unzip_bible()
    main_xml_file = find_main_usfx_file()
    if not main_xml_file:
        print("Error: Could not find the main Bible USFX XML file.")
        exit()

    print(f"Found main Bible file: {os.path.basename(main_xml_file)}")
    
    citation_index, footnotes_index, crossrefs_index = {}, {}, {}
    fn_global_id, cr_global_id = 1, 1
    markdown_parts = { 1: "", 2: "", 3: "" }
    
    book_to_part_map = {}
    part_num = 1
    for book_id in BIBLE_BOOKS.keys():
        book_to_part_map[book_id] = part_num
        if book_id == BOOK_SPLITS.get(part_num):
            part_num += 1

    print("\nStarting to process Bible books...")
    
    tree = etree.parse(main_xml_file)
    root = tree.getroot()
    current_book_id = None
    
    for element in root.iterchildren():
        if element.tag == 'book':
            book_id = element.get('id')
            if book_id in BIBLE_BOOKS:
                current_book_id = book_id
                book_name = BIBLE_BOOKS[current_book_id]
                current_part = book_to_part_map.get(current_book_id)
                print(f"Processing: {book_name}")
                markdown_parts[current_part] += f"## {book_name}\n\n"
            else:
                current_book_id = None

        elif element.tag == 'chapter' and current_book_id:
            chapter_num = element.get('number')
            current_part = book_to_part_map.get(current_book_id)
            book_name = BIBLE_BOOKS[current_book_id]
            markdown_parts[current_part] += f"### Chapter {chapter_num}\n\n"
            chapter_footnotes, chapter_crossrefs = [], []

            for verse in element.findall('.//verse'):
                verse_num = verse.get('number')
                verse_id = f"{current_book_id}.{chapter_num}.{verse_num}"
                text_fragments = [verse.text or ""]
                for child in verse:
                    text_fragments.append(etree.tostring(child, method='text', encoding='unicode'))
                    if child.tail: text_fragments.append(child.tail)
                verse_text = "".join(text_fragments).replace('\n', ' ').strip()
                
                for note in verse.findall('.//note'):
                    caller, note_text = note.get('caller', '*'), ''.join(note.itertext()).strip()
                    if note.get('style') == 'f':
                        marker = f"[^{fn_global_id}]"
                        verse_text = verse_text.replace(caller, marker, 1)
                        chapter_footnotes.append({'marker': fn_global_id, 'id': verse_id, 'text': note_text})
                        footnotes_index[fn_global_id] = {'verse': verse_id, 'caller': caller, 'text': note_text}
                        fn_global_id += 1
                    elif note.get('style') == 'x':
                        marker = f"[[†{cr_global_id}]]"
                        verse_text = verse_text.replace(caller, marker, 1)
                        chapter_crossrefs.append({'marker': cr_global_id, 'id': verse_id, 'text': note_text})
                        crossrefs_index[cr_global_id] = {'verse': verse_id, 'caller': caller, 'text': note_text}
                        cr_global_id += 1
                
                markdown_parts[current_part] += f"**{verse_num}.** {verse_text} `{verse_id}`\n\n"
                citation_index[verse_id] = f"{book_name} {chapter_num}:{verse_num}"

            if chapter_footnotes:
                markdown_parts[current_part] += "---\n\n#### Footnotes\n\n"
                for fn in chapter_footnotes: markdown_parts[current_part] += f"[^{fn['marker']}]: **{fn['id']}** - {fn['text']}\n"
                markdown_parts[current_part] += "\n"
            if chapter_crossrefs:
                markdown_parts[current_part] += "#### Cross-References\n\n"
                for cr in chapter_crossrefs: markdown_parts[current_part] += f"[[†{cr['marker']}]: **{cr['id']}** - See: {cr['text']}\n"
                markdown_parts[current_part] += "\n"

    print("\nSaving final Markdown files...")
    part_titles = {1: "Genesis to Psalms", 2: "Proverbs to Malachi", 3: "The New Testament"}
    for part_num, content in markdown_parts.items():
        filename = f"WEB_Enhanced_Part{part_num}.md"
        output_path = os.path.join(OUTPUT_DIR, filename)
        final_content = f"# Bible Part {part_num}: {part_titles[part_num]}\n\n" + content
        with open(output_path, 'w', encoding='utf-8') as f: f.write(final_content)
        file_size_kb = os.path.getsize(output_path) / 1024
        print(f"  -> Generated: {filename} (Size: {file_size_kb:.1f} KB)")
    
    print("\nSaving index files...")
    for path, data in zip([CITATION_INDEX_PATH, FOOTNOTES_INDEX_PATH, CROSSREFS_INDEX_PATH], [citation_index, footnotes_index, crossrefs_index]):
        with open(path, 'w', encoding='utf-8') as f: json.dump(data, f, indent=4)
        print(f"  -> Generated: {os.path.basename(path)}")

if __name__ == "__main__":
    process_bible()
    print("\nProcessing complete.")