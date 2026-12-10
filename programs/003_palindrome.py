def is_palindrome(text):
    cleaned = "".join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]

word = input("Enter a word or phrase: ")
print("Palindrome!" if is_palindrome(word) else "Not a palindrome.")
