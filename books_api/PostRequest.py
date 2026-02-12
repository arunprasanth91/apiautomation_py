import requests


addBook_response = requests.post("http://216.10.245.166/Library/Addbook.php",
              json={
"name":"Learn API automation using python requests module",
"isbn":"2057PRASANTH",
"aisle":"2057",
"author":"PRASANTH",
},headers={'content-type': 'application/json'})

print(addBook_response.status_code)
print(addBook_response.json())
print("ID of the book is {}".format(addBook_response.json()['ID']))
