import re

markdown = """# Title
Some **bold** text and *italic* text.
- item one
- item two"""

html, in_list = [], False
for line in markdown.splitlines():
    line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", line)
    line = re.sub(r"\*(.+?)\*", r"<i>\1</i>", line)
    if line.startswith("- "):
        if not in_list:
            html.append("<ul>")
            in_list = True
        html.append(f"<li>{line[2:]}</li>")
        continue
    if in_list:
        html.append("</ul>")
        in_list = False
    html.append(f"<h1>{line[2:]}</h1>" if line.startswith("# ") else f"<p>{line}</p>")
if in_list:
    html.append("</ul>")
print("\n".join(html))
