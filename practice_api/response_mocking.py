import requests
import responses
import requests_mock
@responses.activate
def test_example(context):
    responses.add(responses.GET, "https://example.com/",
                  json = {'status': 'ok', 'items' : [1,2,3]}, status = 200)

    resp = requests.get("https://example.com/")

    assert resp.status_code == 200
    assert resp.json() == {'status': 'ok', 'items' : [1,2,3]}


# using requests_mock
def test_example_using_request_mock(context, requests_mock):
    requests_mock.get(
        "https://example.com/", json = {'status': 'ok', 'items' : [1,2,3]}, status = 200 )
    resp = requests.get("https://example.com/")
    assert resp.status_code == 200
    assert resp.json() == {'status': 'ok', 'items' : [1,2,3]}


