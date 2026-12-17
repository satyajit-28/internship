from urllib.parse import urlparse, quote, unquote, urlencode, parse_qs, parse_qsl

# urlparse

url = (
    "https://hospital.com:8000/api/doctors/" "?specialization=Cardiology&page=2#results"
)

result = urlparse(url)

print("Schema:", result.scheme)
print("Netloc:", result.netloc)
print("Hostname:", result.hostname)
print("Port:", result.port)
print("Path:", result.path)
print("Query:", result.query)
print("Fragment:", result.fragment)


# quote -> encode special characters

doctor_name = "Dr. Amit & Rahul"
encoded = quote(doctor_name)
print(encoded)


# unquote -> decode encoded data
decoded = unquote(encoded)
print(decoded)


# urlencode -> build query string
params = {
    "name": "Dr. Amit & Rahul",
    "specialization": "Heart & Vascular Care",
    "city": "Pune",
    "page": 2,
}

query_string = urlencode(params)
print(query_string)


# parse_qs -> read query parameters
query = "specialization=Cardiology&city=Pune&page=2"
result = parse_qs(query)
print(result)


# pause_qsl -> read query parameters as pairs
query = "doctor=amit&doctor=rahul&page=2"
result = parse_qsl(query)
print(result)
