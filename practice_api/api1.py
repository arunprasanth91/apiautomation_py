import requests


# Sesssion manager to manage session where we can store auth, cookies, headers
session = requests.session()
session.headers.update({'content-type': 'application/json'})
session.cookies.update( {'visit-month' : 'February'})
session.auth = ("user", "password")

response = session.get('https://httpbin.org/cookies')
print(response.status_code)
print(response.text)

# redirects and Timeout
requests.get("https://httpbin.org/cookies",
                                # disable redirects       # seconds
cookies={'visit-month':'February'},allow_redirects=False, timeout= 1)
print(response.status_code) # will not track redirect status code.
print(response.history) # To check if API has a redirection


# How to send file attachments


response = requests.get("https://petstore.swagger.io/v2/pet/9843217/uploadImage",
                        files={'file': open('cat.jpg','rb')})
print(response.status_code)
print(response.text)

