from tests.conftest import client

def test_create_post():

    # Create a user for this test
    client.post(
        "/auth/signup",
        json={
            "name": "Post User",
            "email": "postuser@gmail.com",
            "password": "12345678"
        }
    )

    # Login
    login = client.post(
        "/auth/login",
        data={
            "username": "postuser@gmail.com",
            "password": "12345678"
        }
    )

    assert login.status_code == 200

    token = login.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    # Create Post
    response = client.post(
        "/posts/",
        headers=headers,
        json={
            "title": "Hello",
            "content": "World"
        }
    )

    assert response.status_code == 201

    body = response.json()

    assert body["title"] == "Hello"


def test_cannot_edit_other_users_post():

    # -----------------------------
    # User 1
    # -----------------------------
    client.post(
        "/auth/signup",
        json={
            "name": "Ali 2",
            "email": "ali2@gmail.com",
            "password": "12345678"
        }
    )

    login = client.post(
        "/auth/login",
        data={
            "username": "ali2@gmail.com",
            "password": "12345678"
        }
    )

    assert login.status_code == 200

    token1 = login.json()["access_token"]

    headers1 = {
        "Authorization": f"Bearer {token1}"
    }

    # User 1 creates a post
    response = client.post(
        "/posts/",
        headers=headers1,
        json={
            "title": "Ali's Post",
            "content": "Hello"
        }
    )

    assert response.status_code == 201

    post_id = response.json()["id"]

    # -----------------------------
    # User 2
    # -----------------------------
    client.post(
        "/auth/signup",
        json={
            "name": "Ahmed",
            "email": "ahmed@gmail.com",
            "password": "12345678"
        }
    )

    login = client.post(
        "/auth/login",
        data={
            "username": "ahmed@gmail.com",
            "password": "12345678"
        }
    )

    assert login.status_code == 200

    token2 = login.json()["access_token"]

    headers2 = {
        "Authorization": f"Bearer {token2}"
    }

    # User 2 tries to edit User 1's post
    response = client.patch(
        f"/posts/{post_id}",
        headers=headers2,
        json={
            "title": "Hacked"
        }
    )

    assert response.status_code == 403
 
    body = response.json()
    assert body["status_code"] == 403
    assert body["message"] == "You can only update your own post."