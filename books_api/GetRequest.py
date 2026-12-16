import requests
import json
from utilities.logger import get_logger

logger = get_logger(__name__)

# Get request

response = requests.get("http://216.10.245.166/Library/GetBook.php",
                        params={"AuthorName":"Rahul Shetty2"})


logger.info(response.status_code)
logger.info(response.headers)
logger.info(response.headers['Content-Type'])
logger.info(response.elapsed.total_seconds()) # to determine how much time took to get response from server.
json_response = response.json()
logger.info(type(json_response))
for response in json_response:
    logger.info("{} {}".format(response['book_name'], response['isbn']))
logger.info(len(json_response))

# retrieve only the book details with isbn as RGHS2
for response in json_response:
    if response['isbn'] == 'RGHS2':
        logger.info(response)
        break


# Example: handling pagination for list-type responses when the API has no built-in pagination.
# We page manually using offset/limit-style params and stop once a page returns fewer
# items than requested (or an empty list), signaling the last page.
def get_all_books(page_size=10):
    all_books = []
    offset = 0
    while True:
        page_response = requests.get(
            "http://216.10.245.166/Library/GetBook.php",
            params={"AuthorName": "Rahul Shetty2", "limit": page_size, "offset": offset}
        )
        page_data = page_response.json()
        if not page_data:
            break
        all_books.extend(page_data)
        if len(page_data) < page_size:
            break
        offset += page_size
    return all_books


all_books = get_all_books()
logger.info("Total books fetched across all pages: {}".format(len(all_books)))

