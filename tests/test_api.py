# tests/test_api.py
import requests
import os

BASE = os.getenv('BASE_URL', 'http://127.0.0.1:5000/api')

def test_health():
    r = requests.get(f"{BASE}/health")
    assert r.status_code == 200
    assert r.json().get('status') == 'ok'

def get_token():
    r = requests.post(f"{BASE}/auth/login", json={"username":"admin","password":"admin123"})
    assert r.status_code == 200
    return r.json()['access_token']

def test_list_books():
    r = requests.get(f"{BASE}/books")
    assert r.status_code == 200
    assert 'books' in r.json()

def test_search_books():
    r = requests.get(f"{BASE}/books/search?title=Harry&author=")
    assert r.status_code == 200
    assert 'results' in r.json()

def test_crud_book():
    token = get_token()
    headers = {"Authorization": f"Bearer {token}"}

    payload = {
        "title":"Test Book",
        "author":"Tester",
        "genre":"Test",
        "year_published":2023,
        "isbn":"TEST-ISBN-001",
        "description":"Demo"
    }

    # Create
    r = requests.post(f"{BASE}/books", json=payload, headers=headers)
    assert r.status_code == 201
    new_id = r.json()['id']

    # Read
    r2 = requests.get(f"{BASE}/books/{new_id}")
    assert r2.status_code == 200

    # Update
    r3 = requests.put(
        f"{BASE}/books/{new_id}",
        json={"title":"Test Book Updated"},
        headers=headers
    )
    assert r3.status_code == 200

    # Delete
    r4 = requests.delete(f"{BASE}/books/{new_id}", headers=headers)
    assert r4.status_code == 200
