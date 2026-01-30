import requests
import pytest

BASE_URL = "https://jsonplaceholder.typicode.com"

def test_get_return():
    response = requests.get(f"{BASE_URL}/posts")

    assert response.status_code == 200

def test_get_list():
    response = requests.get(f"{BASE_URL}/posts")

    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) > 0

def test_get_post_structure():
    post_id = 1
    response = requests.get(f"{BASE_URL}/posts/{post_id}")

    post = response.json()
    assert post['id'] == post_id
    assert 'title' in post
    assert 'body' in post
    assert 'userId' in post

def test_post_create_return():
    new_post = {
        "title": "Test Post",
        "body": "This is a test post body",
        "userId": 1
    }

    response = requests.post(f"{BASE_URL}/posts", json=new_post)

    assert response.status_code == 201

    created_post = response.json()
    assert created_post['title'] == new_post['title']
    assert created_post['body'] == new_post['body']
    assert created_post['userId'] == new_post['userId']
    assert 'id' in created_post

def test_put_update_post():
    post_id = 1
    updated_post = {
        "id": post_id,
        "title": "Updated Title",
        "body": "Updated body content",
        "userId": 1
    }

    response = requests.put(f"{BASE_URL}/posts/{post_id}", json=updated_post)

    assert response.status_code == 200

    result = response.json()
    assert result['title'] == updated_post['title']
    assert result['body'] == updated_post['body']

def test_delete():
    post_id = 1
    response = requests.delete(f"{BASE_URL}/posts/{post_id}")

    assert response.status_code == 200







