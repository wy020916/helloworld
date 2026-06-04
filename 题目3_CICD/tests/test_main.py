from app.main import hello


def test_hello_default():
    assert hello() == "Hello, World!"


def test_hello_name():
    assert hello("GitHub Actions") == "Hello, GitHub Actions!"


def test_hello_empty():
    assert hello("") == "Hello, World!"
