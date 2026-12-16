"""
Examples of auth patterns against the Books GetBook API: JWT, OAuth (requests-oauthlib),
and API key header. Requires: pip install pyjwt requests-oauthlib
"""
import requests
import jwt
from requests_oauthlib import OAuth2Session
from oauthlib.oauth2 import BackendApplicationClient
from utilities.logger import get_logger

logger = get_logger(__name__)

BOOKS_API_URL = "http://216.10.245.166/Library/GetBook.php"


# JWT auth: sign a token locally (or receive one from an auth server) and send it
# as a Bearer token in the Authorization header.
def get_books_with_jwt():
    payload = {"sub": "test-user", "role": "reader"}
    token = jwt.encode(payload, "my-secret-key", algorithm="HS256")

    headers = {"Authorization": "Bearer {}".format(token)}
    response = requests.get(BOOKS_API_URL, params={"AuthorName": "Arun P"}, headers=headers)
    return response


# OAuth2 client-credentials flow via requests-oauthlib: fetch an access token from
# the token endpoint, then let OAuth2Session attach it to the outgoing request.
def get_books_with_oauth():
    client_id = "my-client-id"
    client_secret = "my-client-secret"
    token_url = "https://auth.example.com/oauth/token"

    client = BackendApplicationClient(client_id=client_id)
    oauth = OAuth2Session(client=client)
    oauth.fetch_token(token_url=token_url, client_id=client_id, client_secret=client_secret)

    response = oauth.get(BOOKS_API_URL, params={"AuthorName": "Arun P"})
    return response


# API key header pattern: send a static key issued by the API provider in a
# custom header (commonly X-API-Key) instead of an Authorization scheme.
def get_books_with_api_key():
    headers = {"X-API-Key": "my-static-api-key"}
    response = requests.get(BOOKS_API_URL, params={"AuthorName": "Arun P"}, headers=headers)
    return response


if __name__ == "__main__":
    logger.info(get_books_with_jwt().status_code)
