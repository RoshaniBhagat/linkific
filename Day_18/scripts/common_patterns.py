import re

text = open("Day_18/data/messy_text.txt").read()

email_pattern = r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'

phone_pattern = r'(\+91[- ]?)?[6-9]\d{9}'

url_pattern = r'https?://[^\s]+'

date_pattern = r'\d{2}/\d{2}/\d{4}|\d{4}-\d{2}-\d{2}'

ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'

print("Emails")
print(re.findall(email_pattern, text))

print("\nPhones")
print(re.findall(phone_pattern, text))

print("\nURLs")
print(re.findall(url_pattern, text))

print("\nDates")
print(re.findall(date_pattern, text))

print("\nIP Addresses")
print(re.findall(ip_pattern, text))