import re

ACRONYMS = {
    "ASAP": "as soon as possible",
    "FYI": "for your information",
    "BRB": "be right back",
    "IMO": "in my opinion",
}

def expand(text):
    return re.sub(r"\b[A-Z]{2,}\b", lambda m: ACRONYMS.get(m.group(), m.group()), text)

print(expand("FYI, please reply ASAP. BRB, and NASA agrees IMO."))
