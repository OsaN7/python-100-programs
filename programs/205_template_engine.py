import re

def render(template, **values):
    return re.sub(
        r"\{\{\s*(\w+)\s*\}\}",
        lambda m: str(values.get(m.group(1), m.group(0))),
        template,
    )

print(render("Hello {{ name }}, you have {{count}} new {{ thing }}!",
             name="Asha", count=3))
