try:
    with open('input.txt', 'r', encoding='utf-8') as infile:
        a = int(infile.readline())
        b = int(infile.readline())
        c = int(infile.readline())
    result = str(a / b + c)
except ValueError:
    result = 'data error'
except ZeroDivisionError:
    result = 'division by 0'
with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write(result)