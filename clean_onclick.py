import re

filepath = 'h:/wonder/expertises.html'
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

content = re.sub(r'class="expand-btn"\s+onclick="[^"]*"', 'class="expand-btn"', content)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print('expertises.html inline onclick attributes cleaned.')
