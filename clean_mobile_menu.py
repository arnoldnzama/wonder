import re
import os

base_dir = 'h:/wonder'
files = ['index.html', 'apropos.html', 'expertises.html', 'secteurs.html', 'methodologie.html', 'blog.html', 'contact.html']

for filename in files:
    filepath = os.path.join(base_dir, filename)
    if not os.path.exists(filepath):
        continue
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Remove the inline onclick attribute
    content = re.sub(r'id="mobileMenuBtn"\s*aria-label="Menu"\s*onclick="[^"]*"', 'id="mobileMenuBtn" aria-label="Menu"', content)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

print("Inline onclick removed from mobile menu buttons.")
