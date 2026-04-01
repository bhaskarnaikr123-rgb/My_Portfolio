import sys
import re

file_path = "my_portfolio.html"

try:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # Change mailto back to formsubmit with target="_blank"
    old_target = r'<form class="form" action="mailto:[^"]+" method="POST" enctype="text/plain">'
    new_target = '<form class="form" action="https://formsubmit.co/streetphotography2005@gmail.com" method="POST" target="_blank">'
    
    content = re.sub(old_target, new_target, content)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print("Form repointed to FormSubmit.")
except Exception as e:
    print(f"Error: {e}")
