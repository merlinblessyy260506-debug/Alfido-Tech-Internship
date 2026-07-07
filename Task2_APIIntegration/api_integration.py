# ==========================================
# Alfido Tech Internship - API Integration
# Name:Merlin Blessy Y
# ==========================================

# Import requests library
import requests

try:
    # API URL
    url = "https://jsonplaceholder.typicode.com/users"

    # Fetch data from API
    response = requests.get(url)

    # Check if request is successful
    response.raise_for_status()

    # Convert response to JSON
    users = response.json()

    print("Users from Chennai (Example Search):\n")

    # Filter users whose company name contains "Group"
    found = False
    for user in users:
        if "Group" in user["company"]["name"]:
            print("Name :", user["name"])
            print("Email:", user["email"])
            print("Company:", user["company"]["name"])
            print("-" * 30)
            found = True

    if not found:
        print("No matching users found.")

except requests.exceptions.HTTPError:
    print("HTTP Error occurred.")

except requests.exceptions.ConnectionError:
    print("Connection Error. Check your internet.")

except requests.exceptions.Timeout:
    print("Request Timed Out.")

except requests.exceptions.RequestException as e:
    print("Error:", e)