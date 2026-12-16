import requests
import json
from utilities.configurations import return_config_parser
from utilities.logger import get_logger
from books_utility import get_book_records_for_payload

logger = get_logger(__name__)

with open('addbook.json') as json_file:
    book_content = json.load(json_file)
logger.info(book_content)

# POST CALL
addBook_response = requests.post(return_config_parser()['API']['endpoint']+return_config_parser()['API']['create_book'],
              json=book_content,headers={'content-type': 'application/json'})
logger.info(addBook_response.status_code)
logger.info(addBook_response.json())
logger.info("ID of the book is {}".format(addBook_response.json()['ID']))


# POST CALL with payload from Database

addBook_response = requests.post(return_config_parser()['API']['endpoint']+return_config_parser()['API']['create_book'],
              json=get_book_records_for_payload("PRASANTH"),headers={'content-type': 'application/json'})
logger.info(addBook_response.status_code)
logger.info(addBook_response.json())
logger.info("ID of the book is {}".format(addBook_response.json()['ID']))

# GET CALL
get_response = requests.get(return_config_parser()['API']['endpoint']+return_config_parser()['API']['get_book'],
                        params={"AuthorName":"PRASANTH"})
logger.info(get_response.status_code)
logger.info(get_response.headers)
logger.info(get_response.headers['Content-Type'])
json_response = get_response.json()
logger.info(json_response)

# DELETE CALL

delete_response = requests.delete(return_config_parser()['API']['endpoint']+return_config_parser()['API']['delete_book'],
                json={
"ID":addBook_response.json()['ID']
})
logger.info(delete_response.status_code)
logger.info(delete_response.json())
