import os
import random

def combine_random_txt_files(folder_path='folder-name', output_file='output.txt'):
    
    txt_files = [f for f in os.listdir(folder_path) if f.endswith('.txt')]
    
    if not txt_files:
        print("No .txt files found in the folder.")
        return

    random.shuffle(txt_files)

    seen_lines = set()
    total_lines = 0
    duplicate_lines = 0

    with open(output_file, 'w', encoding='utf-8') as outfile:
        for txt_file in txt_files:
            file_path = os.path.join(folder_path, txt_file)
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as infile:
                    for line in infile:
                        stripped_line = line.strip()
                        if stripped_line and stripped_line not in seen_lines:
                            outfile.write(line)
                            seen_lines.add(stripped_line)
                            total_lines += 1
                        elif stripped_line:
                            duplicate_lines += 1
            except Exception as e:
                print(f"Error reading {txt_file}: {e}")

    print(f"\n✅ Combined {len(txt_files)} files into: {output_file}")
    print(f"Total unique lines written: {total_lines}")
    print(f"Duplicate lines skipped: {duplicate_lines}")

if __name__ == "__main__":
    combine_random_txt_files()
