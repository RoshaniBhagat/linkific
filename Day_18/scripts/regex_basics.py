import re

text = "Python123 Regex 456"

print("Literal:")
print(re.findall("Python", text))

print("\nDigits:")
print(re.findall(r"\d", text))

print("\nWords:")
print(re.findall(r"\w+", text))

print("\nWhitespace:")
print(re.findall(r"\s", text))

print("\nNon Digits:")
print(re.findall(r"\D+", text))

print("\nCharacter Classes:")
print(re.findall(r"[A-Z][a-z]+", text))

print("\nQuantifiers:")
print(re.findall(r"\d+", text))

print("\nAnchors:")
print(re.findall(r"^Python", text))
print(re.findall(r"456$", text))

print("\nGroups:")
match = re.search(r"(\w+)(\d+)", text)

if match:
    print(match.groups())