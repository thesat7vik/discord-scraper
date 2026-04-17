import csv

def classify_title(title):
    title_lower = title.lower()
    
    # Red flags for Media/Trash
    media_keywords = [
        'prank', 'reaction', 'lore', 'episode', 'minecraft', 'gameplay', 
        'how to', 'news', 'president', 'documentary', 'seeds', 'meme', 
        'interview', 'speech', 'funny', 'vlog', 'tutorial', 'dubbing'
    ]
    if any(word in title_lower for word in media_keywords):
        return "Media"
        
    # Green flags for Songs
    song_keywords = [
        'song', 'ost', 'theme', 'music', 'lyrics', 'remix', 'extended', 
        'official video', 'audio', 'soundtrack', 'feat', 'ft.', 'album', 
        'cover', 'instrumental'
    ]
    if any(word in title_lower for word in song_keywords) or " - " in title or "|" in title:
        return "Song"
        
    return "Ambiguous"

# Read the uploaded text file
with open('my_queue_list.txt', 'r', encoding='utf-8') as file:
    lines = [line.strip() for line in file if line.strip()]

songs, media, ambiguous = [], [], []

# Categorize each line
for line in lines:
    category = classify_title(line)
    if category == "Song":
        songs.append([line])
    elif category == "Media":
        media.append([line])
    else:
        ambiguous.append([line])

# Helper function to save lists to CSV
def save_to_csv(filename, data):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Title']) # Header
        writer.writerows(data)

# Export the files
save_to_csv('filtered_songs.csv', songs)
save_to_csv('filtered_media.csv', media)
save_to_csv('needs_review.csv', ambiguous)

print(f"Processed {len(lines)} items.")
print(f"Songs: {len(songs)} -> saved to filtered_songs.csv")
print(f"Media: {len(media)} -> saved to filtered_media.csv")
print(f"Ambiguous: {len(ambiguous)} -> saved to needs_review.csv")