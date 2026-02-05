#!/usr/bin/env python3
"""
Creates a color-coded HTML document from the architecture markdown
"""

import re

def convert_markdown_to_colored_html(md_file):
    with open(md_file, 'r') as f:
        content = f.read()

    # Replace color emojis with styled spans
    color_map = {
        '🟢': '<span style="color: #28a745; font-weight: bold;">●</span>',  # Green
        '🔵': '<span style="color: #007bff; font-weight: bold;">●</span>',  # Blue
        '🟡': '<span style="color: #ffc107; font-weight: bold;">●</span>',  # Yellow
        '🔴': '<span style="color: #dc3545; font-weight: bold;">●</span>',  # Red
        '🟣': '<span style="color: #6f42c1; font-weight: bold;">●</span>',  # Purple
        '🟠': '<span style="color: #fd7e14; font-weight: bold;">●</span>',  # Orange
    }

    for emoji, html in color_map.items():
        content = content.replace(emoji, html)

    # Convert markdown headers
    content = re.sub(r'^# (.*?)$', r'<h1>\1</h1>', content, flags=re.MULTILINE)
    content = re.sub(r'^## (.*?)$', r'<h2>\1</h2>', content, flags=re.MULTILINE)
    content = re.sub(r'^### (.*?)$', r'<h3>\1</h3>', content, flags=re.MULTILINE)

    # Convert code blocks
    def replace_code_block(match):
        code = match.group(1)
        # Add syntax highlighting classes
        code = code.replace('GET ', '<span class="http-get">GET</span> ')
        code = code.replace('POST ', '<span class="http-post">POST</span> ')
        code = code.replace('PUT ', '<span class="http-put">PUT</span> ')
        code = code.replace('DELETE ', '<span class="http-delete">DELETE</span> ')
        return f'<pre><code>{code}</code></pre>'

    content = re.sub(r'```(?:sql|json|bash)?\n(.*?)\n```', replace_code_block, content, flags=re.DOTALL)

    # Convert inline code
    content = re.sub(r'`([^`]+)`', r'<code>\1</code>', content)

    # Convert bold
    content = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', content)

    # Convert tables
    def convert_table(text):
        lines = text.strip().split('\n')
        if len(lines) < 3:
            return text

        table_html = '<table class="api-table">\n'

        # Header
        headers = [h.strip() for h in lines[0].split('|')[1:-1]]
        table_html += '<thead><tr>'
        for header in headers:
            table_html += f'<th>{header}</th>'
        table_html += '</tr></thead>\n<tbody>\n'

        # Skip separator line, process data rows
        for line in lines[2:]:
            cells = [c.strip() for c in line.split('|')[1:-1]]
            table_html += '<tr>'
            for cell in cells:
                table_html += f'<td>{cell}</td>'
            table_html += '</tr>\n'

        table_html += '</tbody></table>'
        return table_html

    # Find and convert tables
    table_pattern = r'\|[^\n]+\|\n\|[-:\s|]+\|\n(\|[^\n]+\|\n)+'
    content = re.sub(table_pattern, lambda m: convert_table(m.group(0)), content)

    # Convert horizontal rules
    content = re.sub(r'^---$', r'<hr>', content, flags=re.MULTILINE)

    # Wrap remaining text in paragraphs
    lines = content.split('\n')
    processed = []
    for line in lines:
        line = line.strip()
        if line and not line.startswith('<') and not line.startswith('│') and not line.startswith('├') and not line.startswith('└') and not line.startswith('┌') and not line.startswith('┐') and not line.startswith('┘') and not line.startswith('┴') and not line.startswith('┬'):
            if not any(line.startswith(tag) for tag in ['<h1', '<h2', '<h3', '<pre', '<table', '<hr', '<ul', '<li']):
                line = f'<p>{line}</p>'
        processed.append(line)

    content = '\n'.join(processed)

    return content

# Read and convert
html_body = convert_markdown_to_colored_html('ARCHITECTURE_FLOW_COMPACT.md')

# Create full HTML with professional styling
html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>User Management System - Architecture Guide</title>
    <style>
        @page {{
            size: A4;
            margin: 15mm;
        }}

        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: white;
            padding: 20px;
            max-width: 210mm;
            margin: 0 auto;
        }}

        h1 {{
            color: #1a1a1a;
            font-size: 28px;
            margin: 20px 0 15px 0;
            padding: 15px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 8px;
            text-align: center;
            page-break-before: always;
        }}

        h1:first-of-type {{
            page-break-before: avoid;
        }}

        h2 {{
            color: #2c3e50;
            font-size: 20px;
            margin: 25px 0 12px 0;
            padding: 10px 15px;
            background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
            color: white;
            border-radius: 6px;
            page-break-after: avoid;
        }}

        h3 {{
            color: #34495e;
            font-size: 16px;
            margin: 15px 0 8px 0;
            padding: 8px 12px;
            background: #e3f2fd;
            border-left: 4px solid #2196f3;
            border-radius: 4px;
        }}

        p {{
            margin: 8px 0;
            text-align: justify;
        }}

        pre {{
            background: #2d2d2d;
            color: #f8f8f2;
            padding: 15px;
            border-radius: 6px;
            overflow-x: auto;
            margin: 12px 0;
            font-family: 'Courier New', monospace;
            font-size: 11px;
            line-height: 1.5;
            page-break-inside: avoid;
        }}

        code {{
            background: #f4f4f4;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
            font-size: 12px;
            color: #e83e8c;
        }}

        pre code {{
            background: transparent;
            padding: 0;
            color: #f8f8f2;
        }}

        table.api-table {{
            width: 100%;
            border-collapse: collapse;
            margin: 15px 0;
            font-size: 12px;
            page-break-inside: avoid;
        }}

        table.api-table th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 10px;
            text-align: left;
            font-weight: 600;
        }}

        table.api-table td {{
            padding: 8px 10px;
            border: 1px solid #dee2e6;
        }}

        table.api-table tr:nth-child(even) {{
            background: #f8f9fa;
        }}

        table.api-table tr:hover {{
            background: #e3f2fd;
        }}

        hr {{
            border: none;
            border-top: 2px solid #e0e0e0;
            margin: 20px 0;
        }}

        .http-get {{ color: #28a745; font-weight: bold; }}
        .http-post {{ color: #007bff; font-weight: bold; }}
        .http-put {{ color: #ffc107; font-weight: bold; }}
        .http-delete {{ color: #dc3545; font-weight: bold; }}

        /* Color legend styles */
        span[style*="color: #28a745"] {{
            background: #d4edda;
            padding: 2px 6px;
            border-radius: 50%;
            margin: 0 3px;
        }}
        span[style*="color: #007bff"] {{
            background: #cce5ff;
            padding: 2px 6px;
            border-radius: 50%;
            margin: 0 3px;
        }}
        span[style*="color: #ffc107"] {{
            background: #fff3cd;
            padding: 2px 6px;
            border-radius: 50%;
            margin: 0 3px;
        }}
        span[style*="color: #dc3545"] {{
            background: #f8d7da;
            padding: 2px 6px;
            border-radius: 50%;
            margin: 0 3px;
        }}
        span[style*="color: #6f42c1"] {{
            background: #e2d9f3;
            padding: 2px 6px;
            border-radius: 50%;
            margin: 0 3px;
        }}
        span[style*="color: #fd7e14"] {{
            background: #ffe5d0;
            padding: 2px 6px;
            border-radius: 50%;
            margin: 0 3px;
        }}

        @media print {{
            body {{
                padding: 0;
            }}

            h1, h2, h3 {{
                page-break-after: avoid;
            }}

            pre, table {{
                page-break-inside: avoid;
            }}
        }}
    </style>
</head>
<body>
{html_body}
</body>
</html>
"""

# Write HTML file
with open('ARCHITECTURE_FLOW_COMPACT.html', 'w') as f:
    f.write(html_template)

print("✅ Compact HTML created: ARCHITECTURE_FLOW_COMPACT.html")
print("\nOpening in browser for PDF conversion...")
