
import os
import re

root_dir = r"c:\My Web Sites\Hospital\html.awaikenthemes.com\denture"

def remove_balanced_div(content, class_name):
    start_pattern = f'<div class="{class_name}"'
    start_pos = content.find(start_pattern)
    if start_pos == -1:
        # Try finding with extra classes
        pattern = re.compile(f'<div class="[^"]*\\b{class_name}\\b[^"]*"')
        match = pattern.search(content)
        if not match:
            return content
        start_pos = match.start()
    
    # Identify the full start tag to move past it
    tag_end = content.find('>', start_pos) + 1
    
    # Count matching divs
    depth = 1
    current_pos = tag_end
    
    while depth > 0 and current_pos < len(content):
        next_div_open = content.find('<div', current_pos)
        next_div_close = content.find('</div>', current_pos)
        
        if next_div_close == -1:
            break # Malformed HTML
            
        if next_div_open != -1 and next_div_open < next_div_close:
            depth += 1
            current_pos = next_div_open + 4
        else:
            depth -= 1
            current_pos = next_div_close + 6
            
    if depth == 0:
        # Remove the section
        print(f"  Removed section: {class_name}")
        return content[:start_pos] + content[current_pos:]
    else:
        print(f"  Failed to find end of section {class_name}")
        return content

def update_file(filepath):
    print(f"Processing {os.path.basename(filepath)}...")
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    
    original_len = len(content)
    
    # 1. Remove Sections
    content = remove_balanced_div(content, "our-team")
    content = remove_balanced_div(content, "our-case-study") # Guessing class name
    content = remove_balanced_div(content, "case-study")     # Another guess
    
    # 2. Update Navbar (Home Links)
    # Remove submenu for index variants
    home_submenu_pattern = r'<li class="nav-item submenu"><a class="nav-link" href="index-2.html">Home</a>\s*<ul>.*?</ul>\s*</li>'
    content = re.sub(home_submenu_pattern, '<li class="nav-item"><a class="nav-link" href="index.html">Home</a></li>', content, flags=re.DOTALL)
    
    # 3. Update Navbar (Pages Links)
    # Filter out deleted pages from the Pages submenu
    pages_submenu_start = content.find('<li class="nav-item submenu"><a class="nav-link" href="#">Pages</a>')
    if pages_submenu_start != -1:
        # We can just construct the strictly desired list
        wanted_pages_block = """<li class="nav-item submenu"><a class="nav-link" href="#">Pages</a>
                                    <ul>                                        
                                        <li class="nav-item"><a class="nav-link" href="service-single.html">Service Details</a></li>
                                        <li class="nav-item"><a class="nav-link" href="blog-single.html">Blog Details</a></li>
                                        <li class="nav-item"><a class="nav-link" href="testimonials.html">Testimonials</a></li>
                                        <li class="nav-item"><a class="nav-link" href="image-gallery.html">Image Gallery</a></li>
                                    </ul>
                                </li>"""
        
        # Find the end of the UL inside this LI
        # This is tricky with regex. I'll rely on a broader replacement if the structure matches `index.html` logic.
        # Logic: Replace the whole Pages LI block if it looks like the original.
        # Or just use replace for specific lines if they are consistent.
        lines_to_remove = [
            'href="case-study.html"', 'href="case-study-single.html"',
            'href="team.html"', 'href="team-single.html"',
            'href="video-gallery.html"', 'href="faqs.html"', 'href="404.html"'
        ]
        # Regex to remove lines containing these
        for target in lines_to_remove:
            content = re.sub(f'.*{re.escape(target)}.*\n?', '', content)
            
    # 4. Update Contact Info & Footer
    content = content.replace("00-123-254-896", "0712345678")
    content = content.replace("+123-254-896", "0712345678")
    content = content.replace("+0-123-254-896", "0712345678")
    content = content.replace("support@domain.com", "marurui hos@gmail.com")
    content = content.replace("Domain@gmail.com", "marurui hos@gmail.com")
    content = content.replace("domain@gmail.com", "marurui hos@gmail.com")
    content = content.replace("789345601", "0712345678")
    content = content.replace("(+0) 0712345678", "0712345678") # Correction if replace overlapped
    
    # 5. WhatsApp Icon & Font Size
    if ".whatsapp-float" not in content:
        style_block = """
    <style>
        html { font-size: 14px; } 
        .whatsapp-float {
            position: fixed;
            width: 60px;
            height: 60px;
            bottom: 40px;
            right: 40px;
            background-color: #25d366;
            color: #FFF;
            border-radius: 50px;
            text-align: center;
            font-size: 30px;
            box-shadow: 2px 2px 3px #999;
            z-index: 1000;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .whatsapp-float:hover {
            background-color: #128C7E;
            color: #FFF;
        }
        .whatsapp-float i {
            margin-top: 0px; 
        }
    </style>
"""
        content = content.replace("</title>", "</title>" + style_block)
        
        wa_html = """
    <a href="https://wa.me/254712345678" class="whatsapp-float" target="_blank">
        <i class="fa-brands fa-whatsapp"></i>
    </a>
</body>"""
        content = content.replace("</body>", wa_html)

    # 6. Title
    content = re.sub(r'<title>.*?</title>', '<title>Dental Clinic - Marurui, Nairobi</title>', content)
    
    # 7. Remove HTTrack
    content = re.sub(r'<!-- Mirrored from .*? -->', '', content)
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

for filename in os.listdir(root_dir):
    if filename.endswith(".html"):
        update_file(os.path.join(root_dir, filename))
