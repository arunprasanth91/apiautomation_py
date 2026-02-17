import requests
import json
from utilities.configurations import return_config_parser
from behave import *
import datetime
import random


@given(u'Update the AddBook payload to have different ISBN and AISLE number evertime I add a book')
def step_impl(context):
    today = datetime.datetime.today().strftime("%d%m%y")
    random_num = random.randint(1,100)
    with open('books_api/addbook.json') as book_data:
        book_json = json.load(book_data)
        book_json['isbn'] = today + str(random_num)
        book_json['aisle'] = today + str(random_num)
        json.dump(book_json, open('books_api/addbook.json', 'w'))

def after_scenario(context, scenario):
    print(scenario.tags[0])
    if scenario.tags[0] in ["regression", "smoke"]:
        context.session = requests.Session()
        context.session.headers = {'content-type': 'application/json'}
        context.base_url = return_config_parser()['API']['endpoint']
        context.delete_book_endpoint = return_config_parser()['API']['delete_book']
        print("ID of the book to be deleted is {}".format(context.add_book_json['ID']))
        delete_response = context.session.delete(
            context.base_url + context.delete_book_endpoint,
            json={
                "ID": context.add_book_json['ID']
            })
        print(delete_response.status_code)
        print(delete_response.json())

        