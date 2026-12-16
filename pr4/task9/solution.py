import os
with open('input.txt', 'r', encoding='utf-8') as infile:
    lines = infile.readlines()
os.makedirs('simple', exist_ok=True)
output_path = os.path.join('simple', 'output.txt')
with open(output_path, 'w', encoding='utf-8') as outfile:
    for line in lines[1::2]:
        outfile.write(line)