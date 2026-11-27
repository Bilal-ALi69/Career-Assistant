from types import SimpleNamespace

from fastapi.testclient import TestClient

import accounts
import api
from api import app

import pytest


@pytest.fixture(scope="module")
def client():
    # Entering the context runs the app lifespan, which creates the DB tables.
    with TestClient(app) as c:
        yield c


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok"}


def test_password_strength_weak_vs_strong(client):
    weak = client.post("/auth/password-strength", json={"password": "abc"}).json()
    strong = client.post("/auth/password-strength", json={"password": "Str0ng!Passw0rd#2026"}).json()
    assert strong["score"] > weak["score"]


def test_register_login_and_me(client, monkeypatch):
    # Registration checks the email domain's MX record over DNS; stub it so the
    # test runs offline.
    monkeypatch.setattr(
        api,
        "validate_email",
        lambda value, **_: SimpleNamespace(normalized=value, mx=[(10, "mx.example.com")]),
    )
    email = "tester@example.com"
    password = "Str0ng!Passw0rd#2026"
    reg = client.post("/auth/register", json={"email": email, "password": password})
    assert reg.status_code in (200, 201), reg.text

    login = client.post("/auth/login", json={"email": email, "password": password})
    assert login.status_code == 200, login.text
    token = login.json()["access_token"]

    me = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200
    assert me.json()["email"] == email


def test_login_wrong_password_rejected(client):
    res = client.post("/auth/login", json={"email": "nobody@example.com", "password": "Wr0ng!Passw0rd#2026"})
    assert res.status_code == 401


def test_password_hash_roundtrip():
    h = accounts.hash_password("hunter2hunter2")
    assert accounts.verify_password("hunter2hunter2", h)
    assert not accounts.verify_password("nope", h)
