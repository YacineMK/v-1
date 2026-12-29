from types import SimpleNamespace

import pytest
from agno.run.base import RunStatus

import workflow
from agents.orchestrator import Route
from infra.db.models import Chat


class FakeAgent:
    def __init__(self, name, content, calls, status=RunStatus.completed):
        self.name, self.content, self.calls, self.status = name, content, calls, status

    def run(self, prompt):
        self.calls.append((self.name, prompt))
        return SimpleNamespace(content=self.content, status=self.status)


class FakeSandbox:
    build = {"success": True, "output": ""}

    def __init__(self, id):
        self.id = id

    @classmethod
    def create(cls):
        return cls("new")

    def start(self):
        pass

    def run(self, command, timeout):
        return self.build

    def preview(self):
        return {"url": "http://preview"}


@pytest.fixture
def calls(monkeypatch):
    calls = []
    monkeypatch.setattr(workflow, "planner", FakeAgent("planner", "PLAN", calls))
    monkeypatch.setattr(workflow, "designer", FakeAgent("designer", "DESIGN", calls))
    monkeypatch.setattr(workflow, "create_developer", lambda sandbox: FakeAgent("coder", "Built it.", calls))
    monkeypatch.setattr(workflow, "create_qa", lambda sandbox: FakeAgent("qa", "Fine.", calls))
    monkeypatch.setattr(workflow, "Sandbox", FakeSandbox)
    return calls


def run(session, monkeypatch, chat, **route):
    monkeypatch.setattr(workflow, "orchestrator", FakeAgent("orchestrator", Route(**route), []))
    session.add(chat)
    return workflow.run(session, chat, "user: a red shoe shop")


def test_first_build_runs_every_agent(session, calls, monkeypatch):
    chat = Chat(name="Shop")
    result = run(session, monkeypatch, chat, status="ready", mode="create_project")

    assert result == ("completed", "Built it.\n\nPreview: http://preview")
    assert [name for name, _ in calls] == ["planner", "designer", "coder", "qa"]
    assert (chat.plan, chat.design, chat.sandbox_id) == ("PLAN", "DESIGN", "new")
    coder_prompt = dict(calls)["coder"]
    assert all(text in coder_prompt for text in ("a red shoe shop", "PLAN", "DESIGN"))


def test_change_keeps_the_sandbox_and_runs_only_what_is_needed(session, calls, monkeypatch):
    chat = Chat(name="Shop", sandbox_id="old", plan="OLD PLAN", design="OLD")
    run(session, monkeypatch, chat, status="ready", mode="modify_project", agents=["designer"])

    assert [name for name, _ in calls] == ["designer", "coder", "qa"]
    assert (chat.sandbox_id, chat.plan) == ("old", "OLD PLAN")


def test_questions_and_refusals_build_nothing(session, calls, monkeypatch):
    questions = [{"question": "What do you sell?", "options": ["Shoes", "Food"]}]
    assert run(session, monkeypatch, Chat(name="a"), status="need_info", questions=questions) == (
        "completed",
        "What do you sell? (Shoes / Food)",
    )
    assert run(session, monkeypatch, Chat(name="b"), status="blocked", message="No.") == ("completed", "No.")
    assert calls == []


def test_broken_build_is_reported(session, calls, monkeypatch):
    monkeypatch.setattr(FakeSandbox, "build", {"success": False, "output": "error TS2307"})
    status, reply = run(session, monkeypatch, Chat(name="Shop"), status="ready", mode="create_project")
    assert status == "failed" and "TS2307" in reply


def test_model_error_stops_the_build(session, calls, monkeypatch):
    monkeypatch.setattr(workflow, "planner", FakeAgent("planner", "quota exceeded", [], RunStatus.error))
    with pytest.raises(RuntimeError, match="quota"):
        run(session, monkeypatch, Chat(name="Shop"), status="ready", mode="create_project")
