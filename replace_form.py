import sys
import re

file_path = "my_portfolio.html"

try:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    old_content = content
    
    # 1. Update the mailto link 
    content = re.sub(r'hello@framesbybhaskar\.com', 'streetphotography2005@gmail.com', content)

    # 2. Update the form tag
    form_pattern = r'<form class="form" onsubmit="handleSubmit\(event\)">'
    form_replacement = '<form class="form" action="https://formsubmit.co/streetphotography2005@gmail.com" method="POST">'
    content = re.sub(form_pattern, form_replacement, content)

    # 3. Add name attributes to inputs
    content = re.sub(r'<input type="text" placeholder="Your name" required />', r'<input type="text" name="name" placeholder="Your name" required />', content)
    content = re.sub(r'<input type="email" placeholder="your@email.com" required />', r'<input type="email" name="email" placeholder="your@email.com" required />', content)
    content = re.sub(r'<select>', r'<select name="category">', content)
    content = re.sub(r'<textarea placeholder="Tell me about your project..."\s*required></textarea>', r'<textarea name="message" placeholder="Tell me about your project..." required></textarea>', content)
    
    # Add hidden input for captcha disable right before the submit button
    content = re.sub(r'<button type="submit"', r'<input type="hidden" name="_captcha" value="false">\n                    <input type="hidden" name="_template" value="table">\n                    <button type="submit"', content)

    # 4. Remove the javascript handleSubmit function (optional, but cleaner)
    js_pattern = r'// Form\s*function handleSubmit\(e\) \{.*?\}(?=\s*// Active nav)'
    content = re.sub(js_pattern, '', content, flags=re.DOTALL)

    if old_content != content:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)
        print("Form replacement successful.")
    else:
        print("Form was not found or already replaced.")
        
except Exception as e:
    print(f"Error: {e}")
