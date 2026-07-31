import re

text = "Email: john@gmail.com"

print("SEARCH")
print(re.search(r"\S+@\S+", text))

print("\nMATCH")
print(re.match(r"Email", text))

print("\nFINDALL")
print(re.findall(r"\w+", text))

print("\nSUB")
print(re.sub(r"gmail", "company", text))

print("\nCOMPILE")

pattern = re.compile(r"\S+@\S+")

print(pattern.findall(text))

print("\nIGNORECASE")

print(re.findall("email", text, re.IGNORECASE))