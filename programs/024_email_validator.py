import re

pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"
email = input("Enter an email: ")
print("Valid" if re.match(pattern, email) else "Invalid")
