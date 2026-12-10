import re

text = "Call 98-4123-4567 or +977 9801234567. Email: test@example.com"
print("Phones:", re.findall(r"\+?\d[\d -]{7,}\d", text))
print("Emails:", re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", text))
