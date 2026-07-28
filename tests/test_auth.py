from tests.conftest import client

def test_signup():

    response = client.post(
        "/auth/signup",
        json={
            "name": "Ali",
            "email": "ali@gmail.com",
            "password": "12345678"
        }
    )

    assert response.status_code == 201
    

    
def test_login():

    # Create user first
    client.post(
        "/auth/signup",
        json={
            "name": "Ali Login",
            "email": "login@gmail.com",
            "password": "12345678"
        }
    )

    response = client.post(
        "/auth/login",
        data={
            "username": "login@gmail.com",
            "password": "12345678"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data