import pytest
from fastapi.testclient import TestClient

from api import app
from infra.db.models import Chat, Message


@pytest.fixture
def client(session):
    return TestClient(app, headers={"Authorization": "Bearer test"})


def test_rejects_a_wrong_key(client):
    assert client.get("/v1/channels", headers={"Authorization": "Bearer wrong"}).status_code == 401


def test_chat_is_saved_and_listed_in_order(client, session):
    channel = client.post("/v1/channels", json={"name": "Shop"}).json()["id"]
    sent = client.post(
        "/v1/messages", json={"channel_id": channel, "message": "Build a shop", "is_system": True}
    ).json()
    assert (sent["status"], sent["is_system"]) == ("pending", False)

    session.add(Message(channel_id=channel, message="Done", is_system=True, status="completed"))
    session.commit()
    messages = client.get(f"/v1/channels/{channel}/messages").json()
    assert [m["message"] for m in messages] == ["Build a shop", "Done"]
    assert client.get(f"/v1/messages/{sent['id']}").json()["status"] == "pending"


def test_deleted_channel_is_gone(client):
    channel = client.post("/v1/channels", json={"name": "Shop"}).json()["id"]
    message = client.post("/v1/messages", json={"channel_id": channel, "message": "Hi"}).json()["id"]
    client.delete(f"/v1/channels/{channel}")

    assert client.get("/v1/channels").json() == []
    assert client.post("/v1/messages", json={"channel_id": channel, "message": "Hi"}).status_code == 404
    for path in (f"channels/{channel}", f"channels/{channel}/messages", f"messages/{message}"):
        assert client.get(f"/v1/{path}").status_code == 404


def test_no_preview_before_the_first_build(client, session):
    session.add(Chat(id=1, name="Shop"))
    session.commit()
    assert client.get("/v1/channels/1/preview").status_code == 404
