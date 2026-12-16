try:
    with open('input.txt', 'r', encoding='utf-8') as infile:
        lines = infile.readlines()
    n = int(lines[0].strip())
    if len(lines) - 1 == n:
        answer = 'YES'
    else:
        answer = 'NO'
except ValueError:
    answer = 'ERROR'
with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(answer)