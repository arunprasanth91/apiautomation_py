import requests
import json
from utilities.configurations import return_config_parser
from books_utility import get_book_records_for_payload


with open('addbook.json') as json_file:
    book_content = json.load(json_file)
print(book_content)

# POST CALL
addBook_response = requests.post(return_config_parser()['API']['endpoint']+return_config_parser()['API']['create_book'],
              json=book_content,headers={'content-type': 'application/json'})
print(addBook_response.status_code)
print(addBook_response.json())
print("ID of the book is {}".format(addBook_response.json()['ID']))


# POST CALL with payload from Database

addBook_response = requests.post(return_config_parser()['API']['endpoint']+return_config_parser()['API']['create_book'],
              json=get_book_records_for_payload("PRASANTH"),headers={'content-type': 'application/json'})
print(addBook_response.status_code)
print(addBook_response.json())
print("ID of the book is {}".format(addBook_response.json()['ID']))

# GET CALL
get_response = requests.get(return_config_parser()['API']['endpoint']+return_config_parser()['API']['get_book'],
                        params={"AuthorName":"PRASANTH"})
print(get_response.status_code)
print(get_response.headers)
print(get_response.headers['Content-Type'])
json_response = get_response.json()
print(json_response)

# DELETE CALL

delete_response = requests.delete(return_config_parser()['API']['endpoint']+return_config_parser()['API']['delete_book'],
                json={
"ID":addBook_response.json()['ID']
})
print(delete_response.status_code)
print(delete_response.json())