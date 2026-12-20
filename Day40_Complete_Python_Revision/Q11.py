# Q11. Requests and API

# Create a program that fetches information from a public API.

# Steps:

    # Install and import requests.
    # Send a GET request to a suitable public API.
    # Check the response status code.
    # Convert the response into JSON.
    # Display selected information.
    # Handle request errors and timeouts

# ----------------------------------------------------------------


import requests

url = "https://jsonplaceholder.typicode.com/users/1"

try:
    # Step 1: Send GET request
    response = requests.get(url, timeout=5)

    # Step 2: Check status code
    if response.status_code == 200:

        # Step 3: Convert response into JSON
        data = response.json()

        # Step 4: Display selected information
        print("User Information")
        print("ID:", data["id"])
        print("Name:", data["name"])
        print("Email:", data["email"])
        print("Phone:", data["phone"])
        print("City:", data["address"]["city"])

    else:
        print("Request failed!")
        print("Status Code:", response.status_code)

# Handle timeout error
except requests.exceptions.Timeout:
    print("Error: Request timed out!")

# Handle connection error
except requests.exceptions.ConnectionError:
    print("Error: Unable to connect to API!")

# Handle other request errors
except requests.exceptions.RequestException as e:
    print("Request Error:", e)

# Handle invalid JSON response
except ValueError:
    print("Error: Invalid JSON response!")