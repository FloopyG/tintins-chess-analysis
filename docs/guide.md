# Setup and everyday use

[Project home](../README.md) · [Game review](review.md) · [Move coach and library](move-coach.md) · [Test instructions](../CONTRIBUTING.md)

## Choose a setup

**Desktop launcher.** [Download the fork ZIP](https://github.com/FloopyG/tintins-chess-analysis/archive/refs/heads/main.zip) and extract the whole folder somewhere writable. The source includes the board and its assets. The launcher can install [uv](https://docs.astral.sh/uv/), fetch Python and dependencies, and use your installed Stockfish or obtain a build. It may invoke your operating system’s package manager. Initial setup needs internet.

| System | In the extracted folder |
| --- | --- |
| Windows | Run `Tintin's AI Chess Analysis.bat`. Keep the launcher window open while reviewing. |
| macOS / Linux | In a terminal, run `chmod +x install.sh` if needed, then `bash "Tintin's AI Chess Analysis.command"`. |
| macOS app bundle | For a local build, run `bash scripts/build_app.sh` on a Mac. The app appears in the project root. |

**Terminal setup.** With Git and uv installed, run the following in a terminal. The project requires Python 3.11 or later. The downloader uses an existing engine if it finds one.

```sh
git clone https://github.com/FloopyG/tintins-chess-analysis.git
cd tintins-chess-analysis
uv sync --locked
uv run python scripts/download_stockfish.py
uv run python -m server.doctor
uv run python scripts/run_web.py --serve
```

Open [the board](http://127.0.0.1:8765/) if it does not appear automatically. Stop the terminal process with Ctrl+C. The launcher sets `CHESS_APP_MODE=1` for welcome, startup sync and exit when the browser closes. The plain `--serve` command leaves the server running and lets you start directly with a PGN.

## Review a game

1. **Link an account.** Enter your public username on the welcome screen or under **Settings → Account**. Set Chess.com and Lichess usernames separately. Additional handles in **Other accounts** help match reviews to one profile. A Chess.com password is unnecessary.
2. **Choose a source.** Open **Games**. Use **My games → Sync** to refresh linked accounts immediately. To import a file, choose **Paste PGN → Upload .pgn**, select your side or Auto, then **Analyze**. For several games, supply the shared player’s username if detection is ambiguous.
3. **Read the report.** You can step through the moves while Stockfish works. Select a classification count, a particular move or a point on the graph. The score next to a move uses White’s perspective even when Black is at the bottom. A plus sign favors White. A small edge can still be a balanced game in practice.
4. **Try the idea.** Select **Try** beside the recommended move or play a legal alternative. **Return to position** takes you back to the game. Turn on **Best lines** to compare continuations, or **Threats** for a look at the opponent’s ideas.
5. **Practice.** In **Puzzles → From your games**, try the original position again. Stockfish accepts moves within the allowed win-chance loss. These attempts are unrated. **Tactics** offers rated puzzles and a weakness filter. **Storm** is a timed, unrated mode.

**Sync behavior.** The Chess.com default is five recent games. You can set a window of 1–50 in **Settings → Account**. A window is a lookback limit, not a complete archive. Use a multi-game PGN for older games. A game can take time to appear in the public feed. The app saves the PGN first, then queues analysis independently of the board. A second sync can resume an interrupted import. Searching another username does not link that account.

**History and scores.** Switching to another game keeps the library intact. **My games** lists saved positions and completed reviews in play order, newest first. Only completed reviews contribute to **Insights**. Short games, unusual time controls, engine versions and search depth all affect score comparisons. See [the calculation and limitations](review.md).

## Optional AI coach

Move notes, game grades, historical statistics and puzzle checking work without an AI service. A configured model adds position-aware questions, game summaries and puzzle explanations.

### OpenAI Codex with ChatGPT

1. Install the current [Codex CLI](https://developers.openai.com/codex/cli/) or use the bundled Windows desktop binary if detected.
2. Run `codex login` and choose ChatGPT. Check `codex login status` in the same operating system account that launches the board.
3. Select **Settings → Engine & AI → OpenAI Codex · ChatGPT** and save. Reopen the panel and select **Check saved connection**.
4. Open **AI coach** and ask a concrete question about a completed game, such as “Why can Black take my bishop here?”

The adapter uses [non-interactive Codex](https://developers.openai.com/codex/noninteractive/) in a temporary directory. It requests a read-only sandbox and disables shell tools, apps, plugins, computer use, web search, subagents and memory reads. It passes chess text on standard input. Follow-ups use a short in-memory conversation. This mode checks for a ChatGPT login and does not use a supplied OpenAI API key. Requests count toward your account’s usage limits.

If multiple versions are installed, set `CHESS_CODEX_PATH` to the absolute path of a current executable. A working sign-in alone does not guarantee support for all the required flags. Update an older CLI if it reports an unknown argument.

### Other providers

| Choice | Setup |
| --- | --- |
| Claude Code | Install and sign in to [Claude Code](https://code.claude.com/docs/en/quickstart), select **Claude Code** in Engine & AI and save. |
| Local model | Start Ollama, LM Studio or another compatible server with a loaded chat model. Under **Other AI providers**, choose **Detect models** or enter the base URL and model. A typical LM Studio URL is `http://localhost:1234/v1`. |
| Hosted API | Under **Other AI providers**, supply the compatible endpoint, model and provider key, or enter an Anthropic key. Provider charges may apply. |

**Priority matters.** A custom model URL takes precedence over an Anthropic key, which takes precedence over the selected CLI. Clear overrides you no longer want. Save before checking the connection.

### MCP for Claude Code

The project includes [a project-scoped MCP configuration](../.mcp.json). With uv, Stockfish and dependencies available, open Claude Code in the checkout. Review the project configuration before enabling it. Ask it to analyze a PGN or fetch a game, then request the engine line or navigate to a mistake. The terminal integration and board share a session in this mode. Stop a separately running board on the same port first. This integration is independent of the browser’s Codex setting.

## Engine and data settings

In **Settings → Engine & AI** choose a review depth of 14, 16, 18 or 20. The default is 16. To use [Stockfish 19](https://github.com/official-stockfish/Stockfish/releases/tag/sf_19), extract the appropriate executable and set **Stockfish path**. The project’s direct-download fallback currently pins Stockfish 18. An engine provided by a package manager may differ. The report displays the engine that actually performed that review.

Changing the depth preserves the last completed review. Select **Reanalyze at current settings** on the Report tab to evaluate that game again at the new depth. The separate Brilliant verification search uses depth 18. It cannot change a move’s accuracy or a player’s rating.

**Find your data under Settings → About → Data folder.** The default locations are shared with the original project.

| Platform | Default folder |
| --- | --- |
| Windows | `%APPDATA%\Tintin AI Chess Analysis\data` |
| macOS | `~/Library/Application Support/Tintin AI Chess Analysis/data` |
| Linux | `$XDG_DATA_HOME/tintin-ai-chess-analysis/data` or `~/.local/share/tintin-ai-chess-analysis/data` |

To test this fork separately, set `CHESS_DATA_DIR` before the first launch. These examples apply only to the current terminal and its children. The variable controls game data. uv, Python and their caches have separate installation settings.

**PowerShell**

```powershell
$env:CHESS_DATA_DIR = Join-Path $HOME "ChessReviewSandbox"
uv run python scripts/run_web.py docs/examples/opera-game.pgn white
```

**macOS / Linux**

```sh
CHESS_DATA_DIR="$HOME/ChessReviewSandbox" uv run python scripts/run_web.py docs/examples/opera-game.pgn white
```

### Configuration reference

Saved settings override environment defaults where both are available. See [server/config.py](../server/config.py) for the full list.

| Environment variable | Purpose |
| --- | --- |
| `CHESS_DATA_DIR` | Directory for settings, game data, profiles and caches |
| `CHESS_USERNAME`, `CHESS_CHESSCOM_USERNAME` | Lichess and Chess.com usernames, respectively |
| `CHESS_ALIASES` | Additional handles for profile matching |
| `CHESS_CHESSCOM_SYNC`, `CHESS_CHESSCOM_SYNC_MAX` | Automatic sync switch and lookback count |
| `STOCKFISH_PATH`, `CHESS_SWEEP_DEPTH` | Engine executable and full-game search depth |
| `CHESS_ENGINE_THREADS`, `CHESS_ENGINE_HASH_MB` | Defaults of two threads and 128 MB hash per engine |
| `CHESS_COACH_PROVIDER`, `CHESS_CODEX_PATH` | CLI provider (`codex` or `claude`) and optional Codex executable |
| `CHESS_LOCAL_LLM_BASE_URL`, `CHESS_LOCAL_LLM_MODEL` | Base URL and model for a compatible service |
| `CHESS_WEB_PORT`, `CHESS_WEB_OPEN` | Local server port and browser launch preference |
| `CHESS_PUZZLE_DOWNLOAD=0`, `CHESS_TABLEBASE=0` | Disable new puzzle downloads or online endgame lookups |
| `CHESS_UPDATE_CHECK=0` | Disable GitHub release checks |

## Privacy, backups and updates

- **On this computer.** The data directory can contain PGNs, player names, settings, API keys, cached summaries and training progress. Keep it private. Do not include it with a bug report.
- **Online.** Sync contacts linked platforms. Other network features include GitHub checks and puzzle downloads, a Lichess connectivity check and some endgame lookups. A hosted coach receives the question and relevant position, moves, evaluation and game context. **Settings → Coaching** controls history personalization and automatic summaries. A local model keeps model requests local when pointed at a local server.
- **Backup.** Close the board and stop any other server using this directory. Copy the entire data folder, including `library.sqlite3`, `history/`, `analysis-cache/`, `profiles/`, `puzzles/` and `settings.json`. Restore it with the app closed. Avoid running two versions against the same directory at the same time.
- **Update a clone.** In a clean checkout of this fork’s `main` branch use `git pull --ff-only origin main`, then `uv sync --locked`. Keep personal changes on a separate branch.
- **Update a ZIP install.** Extract a fresh copy into a new folder. Launch with the same data directory. Keep the previous folder until you have checked your library. The in-app check looks for tagged releases. A newer commit on the branch does not necessarily trigger an update notice.

## Use a phone on your network

Enable **Allow other devices on my network to connect** in **Settings → Engine & AI** and restart the app. Open **Phone** on the desktop and scan the pairing QR code from a device on the same trusted Wi-Fi. Keep the computer running. The pairing link changes on restart. The connection uses HTTP, so keep the link private and avoid untrusted networks and port forwarding. Turn network access off and restart to return to local-only use.

## Troubleshooting

| Symptom | Check |
| --- | --- |
| A launcher opens a blank board | Run `uv run python -m server.doctor` in the project folder. Check the browser address and any error in the launcher window. |
| Port 8765 is already in use | Close the other board or set `CHESS_WEB_PORT` to an unused port before starting. |
| A new game is missing | Check the linked username and lookback window. Select **Sync**. If the platform has not published the game yet, import its PGN. |
| A game is saved without a score | Allow the queue to finish. Check Stockfish, then retry a failed game or refresh the source. |
| No personal puzzles appear | Use the correct account and side. Finish reviewing games that contain eligible mistakes. Confirm the engine is available. |
| Chat cannot connect | Verify the selected provider, saved overrides and CLI login. Engine analysis still works without chat. |
| The library looks empty after an upgrade | Compare the data folder in **About** with your previous installation before importing again. |
