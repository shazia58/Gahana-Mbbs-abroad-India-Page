import base64
import re
import os

os.makedirs('scratch', exist_ok=True)

with open('iframe-embed.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the base64 string
match = re.search(r'base64,([A-Za-z0-9+/=]+)', content)
if match:
    encoded = match.group(1)
    decoded = base64.b64decode(encoded).decode('utf-8')
    with open('scratch/decoded.html', 'w', encoding='utf-8') as out:
        out.write(decoded)
    print("Decoded file size:", len(decoded))
else:
    print("Base64 string not found!")
