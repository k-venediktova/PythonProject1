days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
with open('input.txt', 'r', encoding='utf-8') as infile:
    steps = [int(line.strip()) for line in infile]
averages = []
current_day = 0
for days in days_in_month:
    month_steps = steps[current_day : current_day + days]
    avg = sum(month_steps) / days
    averages.append(str(avg))
    current_day += days
with open('output.txt', 'w', encoding='utf-8') as outfile:
    outfile.write('\n'.join(averages))