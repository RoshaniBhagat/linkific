patterns = {

"Digits":r"\d",

"Non Digits":r"\D",

"Words":r"\w+",

"Whitespace":r"\s",

"Letters":r"[A-Za-z]+",

"Lowercase":r"[a-z]+",

"Uppercase":r"[A-Z]+",

"Numbers":r"\d+",

"Start":r"^",

"End":r"$",

"Email":r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",

"Phone":r"(\+91[- ]?)?[6-9]\d{9}",

"URL":r"https?://[^\s]+",

"IPv4":r"\b(?:\d{1,3}\.){3}\d{1,3}\b",

"Date":r"\d{2}/\d{2}/\d{4}",

"ZIP":r"\d{6}",

"Username":r"\w{5,15}",

"HTML Tag":r"<.*?>",

"Multiple Spaces":r"\s+",

"Special Characters":r"[^A-Za-z0-9 ]"

}

print("Total Patterns:", len(patterns))

for name, pattern in patterns.items():
    print(name, ":", pattern)