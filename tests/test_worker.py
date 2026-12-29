from datetime import datetime

import pytest

import worker
import workflow
from infra.db.models import Chat, Message


@pytest.fixture
def message(session):
    session.add(Chat(id=1, name="Shop"))
    session.add(Message(id=1, channel_id=1, message="Build a shop", status="completed"))
    session.add(Message(id=2, channel_id=1, message="Which kind?", is_system=True, status="completed"))
    session.add(Message(id=3, channel_id=1, message="Shoes"))
    session.add(Message(id=4, channel_id=1, message="Later"))
    session.commit()
    return worker.claim(session)


def test_claims_the_oldest_message_with_its_history(session, message):
    assert (message.id, message.status) == (3, "in_progress")
    assert worker.conversation(session, message) == "user: Build a shop\n\nassistant: Which kind?\n\nuser: Shoes"


def test_skips_deleted_channels(session, message):
    session.get(Chat, 1).deleted_at = datetime.now()
    session.commit()
    assert worker.claim(session) is None


def test_saves_the_reply(session, message, monkeypatch):
    monkeypatch.setattr(workflow, "run", lambda *args: ("completed", "Your shop is ready"))
    worker.process(session, message)
    reply = session.query(Message).order_by(Message.id.desc()).first()
    assert (message.status, reply.message, reply.is_system) == ("completed", "Your shop is ready", True)


def test_tells_the_user_when_a_build_crashes(session, message, monkeypatch):
    def crash(*args):
        raise RuntimeError("no quota")

    monkeypatch.setattr(workflow, "run", crash)
    worker.process(session, message)
    reply = session.query(Message).order_by(Message.id.desc()).first()
    assert message.status == "failed"
    assert "went wrong" in reply.message and "quota" not in reply.message
