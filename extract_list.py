import pandas as pd

# 1. Load your Excel file
# (Ensure the filename matches yours exactly)
file_path = 'messages.xlsx' 
df = pd.read_excel(file_path)

# 2. Extract text between backticks
# This works for both "Successfully added..." and "Queued up..."
# because both use the ` ` symbols.
df['Cleaned_Text'] = df['Content'].str.extract(r'`(.*?)`')

# 3. Remove any empty rows (lines that didn't have backticks)
final_list = df['Cleaned_Text'].dropna().tolist()

# 4. Save the final list to a text file
with open('my_queue_list.txt', 'w', encoding='utf-8') as f:
    for item in final_list:
        f.write(f"{item}\n")

print(f"Done! Created a list with {len(final_list)} items.")