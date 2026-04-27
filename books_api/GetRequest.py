import requests
import json

# Get request

response = requests.get("http://216.10.245.166/Library/GetBook.php",
                        params={"AuthorName":"Rahul Shetty2"})
print(response.status_code)
print(response.headers)
print(response.headers['Content-Type'])
print(response.elapsed.total_seconds()) # to determine how much time took to get response from server.
json_response = response.json()
print(type(json_response))
for response in json_response:
    print(response['book_name'], response['isbn'])
print(len(json_response))

# retrieve only the book details with isbn as RGHS2
for response in json_response:
    if response['isbn'] == 'RGHS2':
        print(response)
        break


