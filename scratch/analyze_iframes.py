import re

with open('sections/all-iframes.html', 'r', encoding='utf-8') as f:
    content = f.read()

print("File size:", len(content))

keywords = ["action", "submit", "forms.zoho", "Name_First", "zf_", "GahanaMBBSIndiaandGeorgia", "PhoneNumber_countrycode"]
for kw in keywords:
    matches = list(re.finditer(kw, content, re.IGNORECASE))
    print(f"Keyword '{kw}' matches count: {len(matches)}")
    if matches:
        print("First 3 matches locations:", [m.start() for m in matches[:3]])
