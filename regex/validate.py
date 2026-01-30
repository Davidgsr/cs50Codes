import re

email = input("What's your email? ").strip()

if re.search(r"^\w+@\w+\.edu|.com|.gov$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")