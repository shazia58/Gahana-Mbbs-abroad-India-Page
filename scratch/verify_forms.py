import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

def analyze_form(form_id):
    print(f"=== Analyzing {form_id} ===")
    pattern = rf'<form[^>]*id="{form_id}"[^>]*>(.*?)</form>'
    match = re.search(pattern, html, re.DOTALL | re.IGNORECASE)
    if not match:
        # Try finding the form tag itself if regex pattern was too strict
        tag_match = re.search(rf'<form[^>]*id="{form_id}"[^>]*>', html, re.IGNORECASE)
        if tag_match:
            print("Found Form Tag:", tag_match.group(0))
        else:
            print(f"Form {form_id} not found!")
        return

    form_tag = re.search(rf'<form[^>]*id="{form_id}"[^>]*>', html, re.IGNORECASE).group(0)
    print("Form Tag:", form_tag)
    
    hidden_fields = re.findall(r'<input[^>]*type="hidden"[^>]*name="([^"]+)"', match.group(0), re.IGNORECASE)
    print("Hidden inputs:", hidden_fields)

analyze_form("formWrap")
analyze_form("exitForm")
