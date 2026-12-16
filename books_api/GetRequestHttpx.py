import httpx
from jsonschema import validate, ValidationError
from utilities.logger import get_logger

logger = get_logger(__name__)

# Get request using httpx

response = httpx.get("http://216.10.245.166/Library/GetBook.php",
                      params={"AuthorName": "Rahul Shetty2"})
logger.info(response.status_code)
logger.info(response.headers)
logger.info(response.headers['content-type'])
logger.info(response.elapsed.total_seconds())  # to determine how much time took to get response from server.
json_response = response.json()
logger.info(type(json_response))
for book in json_response:
    logger.info("{} {}".format(book['book_name'], book['isbn']))
logger.info(len(json_response))

# retrieve only the book details with isbn as RGHS2
for book in json_response:
    if book['isbn'] == 'RGHS2':
        logger.info(book)
        break

# Expected schema for each book record returned by GetBook API
book_schema = {
    "type": "object",
    "properties": {
        "book_name": {"type": "string"},
        "isbn": {"type": "string"},
        "aisle": {"type": "string"},
        "author": {"type": "string"}
    },
    "required": ["book_name", "isbn"]
}

# Schema for the overall response - a list of book records
response_schema = {
    "type": "array",
    "items": book_schema
}

try:
    validate(instance=json_response, schema=response_schema)
    logger.info("Response schema is valid!")
except ValidationError as e:
    logger.error(f"Schema validation failed: {e.message}")
