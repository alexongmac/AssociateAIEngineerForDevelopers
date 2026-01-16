import requests


# print("hello, world!")
# print("I am learning AI")
response = requests.get("https://api.github.com")
print("GitHub API status:", response.status_code)