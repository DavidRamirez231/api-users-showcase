"""
Project 2 — Connecting Python to a Web API (simple version)

Run it from the project folder with:
    python fetch_users.py
"""
import requests
import csv

# 1. Point Python to a live web database (API).
#    NOTE: the data lives at the "/users" endpoint, not just the homepage.
url = "https://jsonplaceholder.typicode.com/users"

try:
    # 2. Request the data from the website.
    response = requests.get(url, timeout=10)

    # 3. If the connection is successful (200 = OK), parse the data.
    if response.status_code == 200:
        web_data = response.json()        # turn the reply into a Python list
        rows = []

        # 4. Extract specific information from each user.
        for user in web_data:
            name = user["name"]
            city = user["address"]["city"]   # 'city' is nested inside 'address'
            email = user["email"]
            print(f"User: {name} | Location: {city} | Contact: {email}")
            rows.append({"name": name, "city": city, "email": email})

        # 5. Save what we pulled to a CSV file so it's reusable.
        with open("users.csv", "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=["name", "city", "email"])
            writer.writeheader()
            writer.writerows(rows)
        print(f"\nSaved {len(rows)} users to users.csv")

    else:
        print(f"Failed to connect. Error code: {response.status_code}")

except Exception as e:
    print(f"An error occurred: {e}")
