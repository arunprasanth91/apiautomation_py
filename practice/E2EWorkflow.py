import requests

# POST CALL
addBook_response = requests.post("http://216.10.245.166/Library/Addbook.php",
              json={
"name":"Learn API automation using python requests module",
"isbn":"2067PRASANTH",
"aisle":"2067",
"author":"PRASANTH",
},headers={'content-type': 'application/json'})

print(addBook_response.status_code)
print(addBook_response.json())
print("ID of the book is {}".format(addBook_response.json()['ID']))

# GET CALL
get_response = requests.get("http://216.10.245.166/Library/GetBook.php",
                        params={"AuthorName":"PRASANTH"})
print(get_response.status_code)
print(get_response.headers)
print(get_response.headers['Content-Type'])
json_response = get_response.json()
print(json_response)

# DELETE CALL

delete_response = requests.delete("http://216.10.245.166/Library/DeleteBook.php",
                json={
"ID":addBook_response.json()['ID']
})
print(delete_response.status_code)
print(delete_response.json())