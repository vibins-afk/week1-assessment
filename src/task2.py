# • Read employees.csv with csv.DictReader and write employees.json and
# high_earners.csv (salary above 50000)


import csv
import json

employees = []

with open("data/employees.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        employees.append(row)

print("Rows read:", len(employees))


with open("data/employees.json", "w") as file:
    json.dump(employees, file, indent=4)

print("employees.json created successfully")

high_earners = []

for emp in employees:
    if int(emp["salary"]) > 50000:
        high_earners.append(emp)

with open("data/high_earners.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=employees[0].keys())

    writer.writeheader()
    writer.writerows(high_earners)

print("High earners:", len(high_earners))


# Store API_KEY in .env, load it with python-dotenv and add .env to .gitignore


import os 
from dotenv import load_dotenv


load_dotenv()

api_key = os.getenv("API_KEY")

print("API key loaded:", api_key is not None)

# GET https://jsonplaceholder.typicode.com/users with timeout=5, print id,
# name and email of the first 3 users and handle Timeout, ConnectionError and a 404 on
# /users/9999

import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=5
    )

    response.raise_for_status()

    users = response.json()

    for user in users[:3]:
        print(
            user["id"],
            "-",
            user["name"],
            "-",
            user["email"]
        )

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to the server")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)


try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/9999",
        timeout=5
    )

    if response.status_code == 404:
        print("/users/9999 -> 404 Not found")

    else:
        response.raise_for_status()

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)



# Parse a nested JSON field with .get() and save the result to users.json

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=5
    )

    response.raise_for_status()

    users = response.json()

    user_details = []

    for user in users:
        details = {
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        }

        user_details.append(details)

    with open("data/users.json", "w") as file:
        json.dump(user_details, file, indent=4)

    print("users.json created successfully")

except requests.exceptions.Timeout:
    print("Error: Request timed out")

except requests.exceptions.ConnectionError:
    print("Error: Unable to connect")

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)