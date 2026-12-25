# Contributing to the review fork

This is [FloopyG’s fork](https://github.com/FloopyG/tintins-chess-analysis) of [Chess-analysis-mcp/tintins-chess-analysis](https://github.com/Chess-analysis-mcp/tintins-chess-analysis). Choose the target before opening a pull request. Changes to this edition belong on the fork’s `main` branch. To propose a change to the original project, start a focused branch from its current `main` and check for overlapping work.

## Local development

Use [uv](https://docs.astral.sh/uv/) and Python 3.11 or newer. From a clone, create a working branch and install the locked development dependencies.

```sh
git switch -c improve-review
uv sync --locked --extra dev
uv run --extra dev pytest
```

The regular tests mock external services. The Stockfish regression tests are skipped unless you set `CHESS_TEST_ENGINE`. No model subscription is required. To exercise the board, use a fresh [data directory](docs/guide.md#engine-and-data-settings) and an installed Stockfish executable. The frontend is served directly, so there is no Node build step.

```sh
uv run python scripts/download_stockfish.py
uv run python -m server.doctor
uv run python scripts/run_web.py docs/examples/opera-game.pgn white
```

### Engine-backed checks

Use a real Stockfish 19 executable for the [historical positions](docs/examples/README.md). Replace the example path. The path is to the executable inside the extracted archive.

**PowerShell**

```powershell
$env:CHESS_TEST_ENGINE = 'C:\Tools\Stockfish\stockfish.exe'
uv run --locked --extra dev pytest
```

**macOS / Linux**

```sh
CHESS_TEST_ENGINE="$(command -v stockfish)" uv run --locked --extra dev pytest
```

Ensure the path resolves to Stockfish 19. A blank variable skips the engine tests. For a shorter run, append `tests/test_brilliance_stockfish.py` to the pytest command.

## Where changes belong

| Concern | Files |
| --- | --- |
| Position evaluation, game scoring, rating | [engine](server/core/engine.py), [evaluation](server/core/evaluation.py), [review](server/core/game_analysis.py) |
| Move notes and extra sacrifice checks | [move coach](server/core/move_coach.py), [verification](server/core/brilliance.py) |
| Imports, analysis queue and deduplication | [library](server/core/library.py), [jobs](server/web/jobs.py), [history routes](server/web/routes_history.py) |
| Coaching prompts and Codex process | [shared prompts](server/claude_bridge.py), [Codex adapter](server/core/codex.py) |
| Board, interactions and styling | [HTML](frontend/index.html), [main script](frontend/main.js), [report renderer](frontend/review.js), [review styles](frontend/review.css) |
| Automated checks | [tests](tests/), [CI configuration](.github/workflows/ci.yml) |

## Review checklist

- Explain the problem, how to reproduce it, the change and any remaining limits. Include the test command and operating system.
- For scoring changes, supply a position or a short legal PGN, the engine version and depth. Distinguish a search change from a scoring change.
- For sync changes, test a repeated import and navigation during analysis. Confirm that completed scores survive, pending games stay visible and browsing another player does not link that account.
- For frontend changes, check a wide desktop and a phone-width viewport. Verify keyboard controls, board orientation, evaluation labels and error states.
- Use public examples or synthetic fixtures. Review `git diff --cached` for usernames, absolute paths, credentials, PGNs, screenshots and logs. Keep private games, model keys, installed binaries, environments and data folders outside the repository.
- Run `git diff --check` and the relevant tests before pushing. Keep fork-specific URLs and distribution settings out of proposals to the original project.

[Setup and troubleshooting](docs/guide.md) · [Scoring method](docs/review.md) · [Annotation rules](docs/move-coach.md)
