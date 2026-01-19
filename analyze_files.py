
import os
import re

root_dir = r"c:\My Web Sites\Hospital\html.awaikenthemes.com\denture"

def analyze_file(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
        
    if '<div class="our-team">' in content:
        print(f"[TEAM] Found in {os.path.basename(filepath)}")
        
    if 'Case Study' in content:
        print(f"[CASE STUDY TEXT] Found in {os.path.basename(filepath)}")
        # Try to find the container div
        match = re.search(r'<div class="([^"]*case-study[^"]*)"', content)
        if match:
             print(f"    [CASE STUDY CLASS] {match.group(1)}")

    if 'index-2.html' in content:
        print(f"[NAV LINKS] Found in {os.path.basename(filepath)}")

for filename in os.listdir(root_dir):
    if filename.endswith(".html"):
        analyze_file(os.path.join(root_dir, filename))
