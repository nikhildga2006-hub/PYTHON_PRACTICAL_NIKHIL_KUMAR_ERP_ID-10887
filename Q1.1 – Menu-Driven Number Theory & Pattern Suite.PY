
# Name: Nikhil Kumar
# Roll No: Your Roll Number
# Unit: 1
# Question No: 1.2

import re

print("===== TEXT FORENSICS & PASSWORD POLICY AUDITOR =====")

# Accept paragraph
paragraph = input("\nEnter a multi-word paragraph: ")

# Accept password
password = input("Enter a candidate password: ")

# Word and sentence count
words = paragraph.split()
sentences = re.split(r'[.!?]+', paragraph)
sentences = [s for s in sentences if s.strip()]

print("\n===== TEXT ANALYSIS REPORT =====")

print("Total Words:", len(words))
print("Total Sentences:", len(sentences))
print("Total Characters:", len(paragraph))

# Character breakdown
uppercase = sum(1 for c in paragraph if c.isupper())
lowercase = sum(1 for c in paragraph if c.islower())
digits = sum(1 for c in paragraph if c.isdigit())
spaces = sum(1 for c in paragraph if c.isspace())
special = sum(
    1 for c in paragraph
    if not c.isalnum() and not c.isspace()
)

print("\nCharacter Breakdown:")
print("Uppercase Letters:", uppercase)
print("Lowercase Letters:", lowercase)
print("Digits:", digits)
print("Special Symbols:", special)
print("Spaces:", spaces)

# Palindrome words
palindromes = []

for word in words:
    clean = re.sub(r'[^a-zA-Z0-9]', '', word).lower()

    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(word)

print("\nPalindrome Words:", palindromes)

# Reverse each word
reversed_words = [word[::-1] for word in words]

print("Reversed Words:", reversed_words)

# Mask email addresses
masked_text = re.sub(
    r'([\w.+-])[A-Za-z0-9._%+-]*@([\w.-]+\.[A-Za-z]{2,})',
    r'\1***@\2',
    paragraph
)

# Mask phone numbers
masked_text = re.sub(
    r'\b\d{10}\b',
    lambda m: '*' * 6 + m.group()[-4:],
    masked_text
)

print("\nMasked Preview:")
print(masked_text)

# Password Policy Auditor
print("\n===== PASSWORD SECURITY REPORT =====")

rules = [
    ("Length >= 10", len(password) >= 10),
    ("Mixed Case", any(c.isupper() for c in password)
     and any(c.islower() for c in password)),
    ("Contains Digit", any(c.isdigit() for c in password)),
    ("Contains Symbol", any(not c.isalnum() and not c.isspace()
                            for c in password)),
    ("No Spaces", not any(c.isspace() for c in password))
]

score = 0

for rule, result in rules:
    print(rule + ":", "PASS" if result else "FAIL")

    if result:
        score += 1

print("\nPassword Strength Score:", score, "/ 5")

if score == 5:
    print("Password Strength: Strong")
elif score >= 3:
    print("Password Strength: Medium")
else:
    print("Password Strength: Weak")

print("\n===== ANALYSIS COMPLETED =====")
