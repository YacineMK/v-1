import json

import pytest

from tools.coding_tools import CodingTools


class FakeSandbox:
    def __init__(self):
        self.files = {"a.ts": "one two two"}
        self.commands = []

    def read(self, path):
        return self.files.get(path)

    def write(self, path, content):
        self.files[path] = content

    def list_files(self, path):
        return list(self.files) if path in (".", "") else None

    def run(self, command, timeout):
        self.commands.append(command)
        return {"success": False, "output": "error TS2307"}


@pytest.fixture
def tools():
    return CodingTools(FakeSandbox())


def test_str_replace_needs_exactly_one_match(tools):
    assert "2 times" in tools.str_replace("a.ts", "two", "2")
    assert "0 times" in tools.str_replace("a.ts", "nine", "9")
    assert "Not found" in tools.str_replace("b.ts", "x", "y")
    tools.str_replace("a.ts", "one", "1")
    assert tools.sandbox.files["a.ts"] == "1 two two"


def test_read_file_also_lists_folders(tools):
    assert tools.read_file("a.ts") == "one two two"
    assert tools.read_file(".") == "a.ts"
    assert tools.read_file("missing") == "Not found: missing"


def test_build_errors_reach_the_agent(tools):
    assert json.loads(tools.run_build()) == {"success": False, "output": "error TS2307"}


def test_names_are_converted_and_quoted(tools):
    tools.install_shadcn_components(["AlertDialog", "x; rm -rf ."])
    assert tools.sandbox.commands[0].endswith("alert-dialog 'x; rm -rf .'")
