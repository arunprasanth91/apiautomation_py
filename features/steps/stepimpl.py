from behave import *
import requests
import json
from utilities.configurations import return_config_parser


@given(u'I have the addBook payload with {isbn} and {aisle} details')
def step_impl(context, isbn, aisle):
    with open('books_api/addbook.json') as book_data:
        book_json = json.load(book_data)
        book_json['isbn'] = isbn
        book_json['aisle'] = aisle
        json.dump(book_json, open('books_api/addbook.json', 'w'))

@given(u'the book details which needs to be added to Library')
def step_impl(context):
    with open('books_api/addbook.json') as book_data:
        context.add_book_json = json.load(book_data)
        context.session = requests.Session()
        context.session.headers = {'content-type': 'application/json'}
        context.base_url = return_config_parser()['API']['endpoint']
        context.create_book_endpoint = return_config_parser()['API']['create_book']


@when(u'we execute the AddBook POSTAPI method')
def step_impl(context):
    print(context.base_url+context.create_book_endpoint)
    context.addBook_response = context.session.post(context.base_url+context.create_book_endpoint, json=context.add_book_json)


@then(u'book is successfully added')
def step_impl(context):
    print(context.addBook_response.status_code)
    print(context.addBook_response.text)
    context.add_book_json = context.addBook_response.json()
    assert context.add_book_json['Msg'] == 'successfully added'
    print("ID of the book is {}".format(context.add_book_json['ID']))