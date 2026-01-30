# https://github.com/davidgsr
import re

url = input("input the url of your github profile: ")

matches = re.search(r"^https?://github.com/([^/]+)", url, re.IGNORECASE)

username = matches.group(1)

print(f"Username: {username.title()}")