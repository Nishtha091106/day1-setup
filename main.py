import requests

username = "Nishtha091106"
r = requests.get(f"https://api.github.com/users/{username}")
data = r.json()

print(f"Name: {data['name']}")
print(f"Public repos: {data['public_repos']}")
print(f"Joined GitHub: {data['created_at'][:10]}")