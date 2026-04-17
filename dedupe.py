# dedupe.py
seen = set()
with open('my_queue_list.txt', 'r', encoding='utf-8') as f_in, \
     open('unique_songs.txt', 'w', encoding='utf-8') as f_out:
    
    for line in f_in:
        clean_line = line.strip()
        # Case-insensitive check to catch "Song" and "song"
        if clean_line.lower() not in seen:
            f_out.write(clean_line + '\n')
            seen.add(clean_line.lower())

print(f"Done! Created 'unique_songs.txt' with all duplicates removed.")