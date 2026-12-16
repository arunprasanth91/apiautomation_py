"""
Examples of retry/backoff handling for flaky endpoints, using tenacity and
urllib3.Retry, against the Books GetBook API. Requires: pip install tenacity
"""
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from utilities.logger import get_logger

logger = get_logger(__name__)

BOOKS_API_URL = "http://216.10.245.166/Library/GetBook.php"


# tenacity: retries the whole function call on failure, with exponential backoff
# between attempts (1s, 2s, 4s, ...), giving up after 3 total attempts.
@retry(
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=1, max=10),
    retry=retry_if_exception_type(requests.exceptions.RequestException)
)
def get_books_with_tenacity():
    response = requests.get(BOOKS_API_URL, params={"AuthorName": "Arun P"}, timeout=5)
    response.raise_for_status()
    return response


# urllib3.Retry: retries happen inside a single session/connection, controlled by
# an HTTPAdapter mounted on the session, before the exception ever reaches the caller.
def get_books_with_urllib3_retry():
    session = requests.Session()
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[500, 502, 503, 504]
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)

    response = session.get(BOOKS_API_URL, params={"AuthorName": "Arun P"}, timeout=5)
    return response


if __name__ == "__main__":
    logger.info(get_books_with_tenacity().status_code)
    logger.info(get_books_with_urllib3_retry().status_code)
