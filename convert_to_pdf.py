#!/usr/bin/env python3
"""
Simple Markdown to HTML converter for Architecture Flow Diagram
Usage: python3 convert_to_pdf.py
"""

import re

def markdown_to_html(md_content):
    """Convert basic markdown to HTML"""
    html = md_content

    # Headers
    html = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', html, flags=re.MULTILINE)
    html = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', html, flags=re.MULTILINE)
    html = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', html, flags=re.MULTILINE)
    html = re.sub(r'^#### (.*?)$', r'<h4>\1</h4>', html, flags=re.MULTILINE)

    # Bold and Italic
    html = re.sub(r'\*\*\*(.*?)\*\*\*', r'<strong><em>\1</em></strong>', html)
    html = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', html)
    html = re.sub(r'\*(.*?)\*', r'<em>\1</em>', html)

    # Code blocks
    html = re.sub(r'```(\w+)?\n(.*?)\n```', r'<pre><code>\2</code></pre>', html, flags=re.DOTALL)
    html = re.sub(r'`(.*?)`', r'<code>\1</code>', html)

    # Lists
    html = re.sub(r'^\- (.*?)$', r'<li>\1</li>', html, flags=re.MULTILINE)
    html = re.sub(r'(<li>.*?</li>\n?)+', r'<ul>\g<0></ul>', html, flags=re.DOTALL)

    # Paragraphs (lines that aren't already HTML)
    lines = html.split('\n')
    processed_lines = []
    for line in lines:
        if line.strip() and not line.strip().startswith('<') and not line.strip().startswith('</'):
            processed_lines.append(f'<p>{line}</p>')
        else:
            processed_lines.append(line)
    html = '\n'.join(processed_lines)

    return html

# Read the markdown file
with open('ARCHITECTURE_FLOW_DIAGRAM.md', 'r') as f:
    md_content = f.read()

# Convert to HTML
html_content = markdown_to_html(md_content)

# Create full HTML document
full_html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>User Management System - Architecture & Flow Diagram</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif;
            line-height: 1.6;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            color: #333;
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
            margin-top: 30px;
        }}
        h2 {{
            color: #34495e;
            border-bottom: 2px solid #95a5a6;
            padding-bottom: 8px;
            margin-top: 25px;
        }}
        h3 {{
            color: #555;
            margin-top: 20px;
        }}
        h4 {{
            color: #666;
        }}
        code {{
            background-color: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Monaco', 'Courier New', monospace;
            font-size: 0.9em;
        }}
        pre {{
            background-color: #2d2d2d;
            color: #f8f8f2;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}
        pre code {{
            background-color: transparent;
            color: inherit;
            padding: 0;
        }}
        ul {{
            margin-left: 20px;
        }}
        li {{
            margin: 5px 0;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 15px 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 10px;
            text-align: left;
        }}
        th {{
            background-color: #3498db;
            color: white;
        }}
        @media print {{
            body {{
                max-width: 100%;
                padding: 10px;
            }}
            h1 {{
                page-break-before: avoid;
            }}
        }}
    </style>
</head>
<body>
{html_content}
</body>
</html>
"""

# Write HTML file
with open('ARCHITECTURE_FLOW_DIAGRAM.html', 'w') as f:
    f.write(full_html)

print("✅ HTML file created: ARCHITECTURE_FLOW_DIAGRAM.html")
print("\nTo convert to PDF:")
print("1. Open ARCHITECTURE_FLOW_DIAGRAM.html in your browser")
print("2. Press Cmd+P (Mac) or Ctrl+P (Windows)")
print("3. Select 'Save as PDF'")
print("4. Save as ARCHITECTURE_FLOW_DIAGRAM.pdf")
print("\nOr wait for Pandoc to install and run:")
print("pandoc ARCHITECTURE_FLOW_DIAGRAM.md -o ARCHITECTURE_FLOW_DIAGRAM.pdf")
