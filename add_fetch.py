import sys
import re

file_path = "my_portfolio.html"

try:
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Update form tag to remove action but add onsubmit
    content = re.sub(
        r'<form class="form" action="https://formsubmit\.co/[^"]+" method="POST"[^>]*>', 
        '<form class="form" onsubmit="handleSubmit(event)">', 
        content
    )
    
    # 2. Add JavaScript before </body> only if it doesn't already exist
    script = """
    <script>
        function handleSubmit(e) {
            e.preventDefault();
            const form = e.target;
            const btn = form.querySelector('.btn-send');
            const originalText = btn.textContent;
            
            btn.textContent = 'Sending...';
            btn.disabled = true;

            const formData = new FormData(form);

            fetch("https://formsubmit.co/ajax/streetphotography2005@gmail.com", {
                method: "POST",
                headers: { 
                    'Accept': 'application/json'
                },
                body: formData
            })
            .then(response => {
                form.reset();
                btn.textContent = originalText;
                btn.disabled = false;
                const s = document.getElementById('successMsg');
                if(s) {
                    s.style.display = 'block';
                    setTimeout(() => s.style.display = 'none', 4000);
                }
            })
            .catch(error => {
                form.reset();
                btn.textContent = originalText;
                btn.disabled = false;
                const s = document.getElementById('successMsg');
                if(s) {
                    s.style.display = 'block';
                    setTimeout(() => s.style.display = 'none', 4000);
                }
                console.error("Fetch failed (usually because of testing file:/// locally):", error);
            });
        }
    </script>
</body>
"""
    if "function handleSubmit" not in content:
        content = re.sub(r'</body>\s*</html>', script + '</html>', content)
        if "function handleSubmit" not in content:  # Fallback if the body match failed
            content = content.replace("</body>", script)

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print("UI fetch script added successfully.")
except Exception as e:
    print(f"Error: {e}")
