from urllib.parse import urlencode, urlparse, parse_qs
import requests

BASE_URL = "http://127.0.0.1:8000/api/doctors/"

params = {
    "name": "Dr. Amit & Rahul",
    "specialization": "Cardiology & Heart Care",
    "experience": 5,
    "page": 1,
}
print("Params: ")
print(params)

# 1. Build query string
query_string = urlencode(params)
print("Query string: ")
print(query_string)

# 2. Build complete URL
url = f"{BASE_URL}?{query_string}"
print("Generated url: ")
print(url)

# 3. inspect URL
parsed = urlparse(url)

print("\nParsed URL:")
print("Path:", parsed.path)
print("Query:", parsed.query)

# 4. Decode query parameters
print("\nDecoded parameters:")
print(parse_qs(parsed.query))


# 5. Send request to Django API
try:
    response = requests.get(url, timeout=10)

    print("\nStatus code:", response.status_code)
    print("Response:", response.text)

except requests.RequestException as error:
    print("Request failed:", error)
