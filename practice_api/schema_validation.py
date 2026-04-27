import requests
from jsonschema import validate, ValidationError

# Define the expected schema
schema = {
    "type": "object",
    "properties": {
        "id": {"type": "number"},
        "name": {"type": "string"},
        "email": {"type": "string", "format": "email"}
    },
    "required": ["id", "name"]
}

# Fetch data from an API
response = requests.get("https://example.com")
data = response.json()

try:
    validate(instance=data, schema=schema)
    print("Schema is valid!")
except ValidationError as e:
    print(f"Schema validation failed: {e.message}")
