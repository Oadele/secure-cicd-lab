from app import app


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json == {"status": "ok"}


def test_home_page_loads():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Secure CI/CD Demo App" in response.data
    
def test_search_endpoint():
    client = app.test_client()
    response = client.get("/search?q=test")
    assert response.status_code == 200
    assert b"Search results for:" in response.data
    assert b"test" in response.data

def test_search_escapes_script_input():
    client = app.test_client()
    response = client.get("/search?q=<script>alert(1)</script>")

    assert response.status_code == 200
    assert b"<script>alert(1)</script>" not in response.data
    assert b"&lt;script&gt;alert(1)&lt;/script&gt;" in response.data
