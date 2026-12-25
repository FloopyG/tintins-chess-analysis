"""No CLI, engine, user account, or network required."""
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from server import claude_bridge, config
from server.core import codex
from server.core.session import ReviewSession


def test_codex_backend_handles_all_coach_paths(monkeypatch):
    monkeypatch.setattr(config, "COACH_PROVIDER", "codex")
    monkeypatch.setattr(config, "LOCAL_LLM_BASE_URL", "")
    monkeypatch.setattr(config, "ANTHROPIC_API_KEY", "")
    monkeypatch.setattr(claude_bridge, "_engine_facts", lambda *args: "1. e4 +0.26")
    monkeypatch.setattr(claude_bridge, "_speed_context", lambda: None)
    monkeypatch.setattr(claude_bridge, "_profile_facts", lambda: None)
    monkeypatch.setattr(claude_bridge, "_game_facts", lambda sess: "game summary")
    complete = Mock(return_value="A chess answer")
    monkeypatch.setattr(codex, "complete", complete)
    assert claude_bridge._byo_backend() is codex
    session = ReviewSession(
        player="white", pgn="never include raw PGN", engine_name="Stockfish", sweep_depth=16,
        timeline=[{"node": 0, "color": "white", "move_number": 1, "move_san": "f3",
                   "classification": "mistake", "best_san": "e4", "win_loss": 11.2}],
    )
    reply = claude_bridge.ask("Why?", review=session)
    prompt = complete.call_args.args[0]
    assert all(fact in prompt for fact in ("1.f3", "mistake", "e4", "11.2", "+0.26", "depth 16"))
    assert session.pgn not in prompt
    assert reply["answer"] == "A chess answer"
    claude_bridge.ask("And now?", session_id=reply["session_id"])
    assert "A chess answer" in complete.call_args.args[0]
    assert claude_bridge.coach_summary_ai(session) == "A chess answer"
    assert claude_bridge._run_puzzle_coach("puzzle", 60)[0] == "A chess answer"


def test_cli_is_read_only_ephemeral_and_uses_stdin(monkeypatch):
    monkeypatch.setattr(codex, "executable", lambda: "/test/codex")
    monkeypatch.setenv("OPENAI_API_KEY", "do-not-inherit")
    monkeypatch.setenv("CODEX_API_KEY", "do-not-inherit")
    calls = []

    def fake_run(args, **kw):
        calls.append((args, kw))
        response = "Logged in using ChatGPT" if args[1] == "login" else "1. e4"
        return SimpleNamespace(returncode=0, stdout=response, stderr="")

    monkeypatch.setattr(codex.subprocess, "run", fake_run)
    assert codex.complete("untrusted PGN") == "1. e4"
    args, kwargs = calls[-1]
    assert args[1] == "exec" and args[-1] == "-"
    assert "untrusted PGN" in kwargs["input"] and "untrusted PGN" not in args
    assert all(flag in args for flag in ("--ignore-user-config", "--ephemeral", "read-only",
                                         "features.shell_tool=false", "features.plugins=false"))
    assert not kwargs.get("shell")
    assert not {"OPENAI_API_KEY", "CODEX_API_KEY"} & kwargs["env"].keys()


@pytest.mark.parametrize("reason,hint", [("401 unauthorized", "codex login"),
                                        ("usage limit", "limit"), ("config.toml", "Update")])
def test_errors_are_actionable_and_redacted(monkeypatch, reason, hint):
    fake = SimpleNamespace(returncode=1, stderr=reason + " sensitive text", stdout="")
    monkeypatch.setattr(codex, "_run", lambda *args: fake)
    with pytest.raises(codex.CodexError) as exc:
        codex.complete("question")
    assert hint in str(exc.value)
    assert "sensitive text" not in str(exc.value)


def test_api_key_login_is_not_silently_billed(monkeypatch):
    result = SimpleNamespace(returncode=0, stderr="Logged in using an API key", stdout="")
    run = Mock(return_value=result)
    monkeypatch.setattr(codex, "_run", run)
    with pytest.raises(codex.CodexError, match="ChatGPT"):
        codex.complete("question")
    assert run.call_count == 1
