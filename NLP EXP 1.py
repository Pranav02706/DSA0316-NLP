import re
text = "My email is hello123@gmail.com and my backup email is test456@yahoo.com"
pattern = r'\w+@\w+\.\w+'
match = re.search(pattern, text)
if match:
    print("First Email Found:", match.group())
all_matches = re.findall(pattern, text)
print("All Emails Found:", all_matches)
