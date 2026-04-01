import sys
import re

file_path = "my_portfolio.html"

try:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Fixing the form submission to use mailto directly (most reliable for local testing)
    form_pattern = r'<form class="form" action="https://formsubmit.co/streetphotography2005@gmail.com" method="POST">'
    form_replacement = '<form class="form" action="mailto:streetphotography2005@gmail.com" method="POST" enctype="text/plain">'
    content = re.sub(form_pattern, form_replacement, content)
    
    # Just in case the previous replacement didn't happen and it's still the old form tag:
    old_form_pattern = r'<form class="form" onsubmit="handleSubmit\(event\)">'
    content = re.sub(old_form_pattern, form_replacement, content)

    # 2. Change cursor: crosshair to normal cursors
    # For body, change to default. For .btn-send, change to pointer.
    # Replace all instances first
    content = content.replace('cursor: crosshair;', 'cursor: default;')
    
    # Now fix the button specifically (if it was changed to default, change to pointer)
    # The .btn-send block:
    # .btn-send { ... cursor: default; ... }
    def btn_cursor_repl(match):
        return match.group(1) + 'cursor: pointer;' + match.group(2)
        
    content = re.sub(r'(\.btn-send\s*{[^}]*?)cursor:\s*default;([^}]*?})', btn_cursor_repl, content)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print("Fixes applied.")
except Exception as e:
    print(f"Error: {e}")
