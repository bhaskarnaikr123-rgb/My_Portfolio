import sys
import re

file_path = "my_portfolio.html"

try:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Exact replacements
    old_content = content
    content = re.sub(r'<title>Street Eye\s*[—\-]\s*Photography Portfolio</title>', r'<title>Frames by Bhaskar — Photography Portfolio</title>', content, flags=re.IGNORECASE)
    content = re.sub(r'logo">STREET<span>EYE</span></a>', r'logo">FRAMES <span>BY BHASKAR</span></a>', content, flags=re.IGNORECASE)
    content = re.sub(r'hero-name">STREET<em>EYE</em></h1>', r'hero-name">FRAMES BY <em>BHASKAR</em></h1>', content, flags=re.IGNORECASE)
    content = re.sub(r'© 2025 StreetEye', r'© 2025 Frames by Bhaskar', content, flags=re.IGNORECASE)
    content = re.sub(r'hello@streeteye\.in', r'hello@framesbybhaskar.com', content, flags=re.IGNORECASE)
    
    if old_content != content:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Replacements successful.")
    else:
        print("No matches were made.")
        
except Exception as e:
    print(f"Error: {e}")
