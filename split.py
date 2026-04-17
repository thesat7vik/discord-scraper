def split_file(filename, lines_per_file=500):
    with open(filename, 'r', encoding='utf-8') as f:
        content = f.readlines()

    for i in range(0, len(content), lines_per_file):
        batch_num = (i // lines_per_file) + 1
        with open(f'split_{batch_num}.txt', 'w', encoding='utf-8') as f_out:
            f_out.writelines(content[i : i + lines_per_file])
    
    print(f"File split into {batch_num} parts.")

split_file('unique_songs.txt')