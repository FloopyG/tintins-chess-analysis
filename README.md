# Tintin’s AI Chess Analysis

Review a finished game, see why a move was flagged, then practice the position that gave you trouble. Stockfish runs on your computer. The move explanations, reports and personal puzzles work without an AI account.

**FloopyG’s community fork** of [Dmitri Demler’s original project](https://github.com/Chess-analysis-mcp/tintins-chess-analysis), based on [v2.2.6](https://github.com/Chess-analysis-mcp/tintins-chess-analysis/tree/v2.2.6). This edition adds a redesigned board, a unified game library, local explanations for both players, verified sacrifice highlights and optional OpenAI Codex coaching.

[Download this fork](https://github.com/FloopyG/tintins-chess-analysis/archive/refs/heads/main.zip) · [Setup and troubleshooting](docs/guide.md) · [How scores work](docs/review.md) · [Contributing](CONTRIBUTING.md)

![Review of Morphy’s Opera Game after 10.Nxb5. The board marks the knight sacrifice and the report shows the line if Black accepts.](docs/screenshots/review.png)

*Paul Morphy’s 10.Nxb5 in the [Opera Game](docs/examples/opera-game.pgn). This example was analyzed locally with Stockfish 19 at depth 16.*

## Get started

1. Download and **extract** the ZIP above, or clone `https://github.com/FloopyG/tintins-chess-analysis.git`.
2. Open the extracted folder and use the launcher for your system.

   | System | Launch |
   | --- | --- |
   | Windows | Double-click `Tintin's AI Chess Analysis.bat`. |
   | macOS or Linux | From the project folder run `bash "Tintin's AI Chess Analysis.command"`. If a ZIP lost its executable permissions, run `chmod +x install.sh` first. |

3. Let setup finish. The first run needs internet and can install uv, a compatible Python environment and Stockfish. The board opens in your browser at [127.0.0.1:8765](http://127.0.0.1:8765/).
4. Enter your **Chess.com** or **Lichess** username on the welcome screen. Open **Games → My games** and select a game. The desktop launcher stops the server shortly after you close the board tab.

The installed engine version can vary. Check the name and depth above the graph. [Choose a specific Stockfish version or a separate data folder](docs/guide.md#engine-and-data-settings) before analyzing a collection.

### Try it without a chess account

With [uv](https://docs.astral.sh/uv/) installed, run these commands from the project folder. Use a different port or close any running copy first.

```sh
uv sync --locked
uv run python scripts/download_stockfish.py
uv run python scripts/run_web.py docs/examples/opera-game.pgn white
```

Select **10.Nxb5** on the move strip. Look at what happens if Black takes the knight, then step forward to compare with the game. Stop a terminal session with **Ctrl+C**.

For your own file, run `uv run python scripts/run_web.py --serve` and choose **Games → Paste PGN → Upload .pgn**. You can also paste several games at once.

## What to explore

| Where | What you can do |
| --- | --- |
| **Report** | Compare accuracy, estimated game ratings, move grades and game phases. Select a count to jump to the matching moves. |
| **Moves** | Step through both sides, try an alternative on the board, or click the evaluation graph. Turn on **Best lines** for a deeper live search. |
| **Coach** note | Read a local explanation of the selected move. A teal **!!** identifies a sacrifice that passed additional engine checks. |
| **AI coach** | Ask a follow-up about a position or get a game summary. Choose Codex, Claude Code, a local model or a compatible API in **Settings → Engine & AI**. |
| **Games → My games** | See recent games from linked accounts and PGN imports together. Sources are labeled, and new games appear before their analysis finishes. |
| **Games → Insights** | See recurring tactics, openings, results and the phase where you tend to lose ground. |
| **Puzzles → From your games** | Retry your own mistakes. **Train my weaknesses** favors related themes in the tactics set. **Storm** is timed practice. |

<details>
<summary>See the phone layout and keyboard controls</summary>

<img src="docs/screenshots/phone.png" width="330" alt="The same knight sacrifice on a narrow board with move navigation and the coaching note below it">

| Key | Action |
| --- | --- |
| ← / → or Space | Previous / next move. Space steps forward. |
| ↑ / ↓ | First / last position |
| P / N | Previous / next flagged mistake |
| F | Flip the board |
| L / T | Toggle best lines / threats |

[Phone setup and network access](docs/guide.md#use-a-phone-on-your-network)

</details>

## Privacy and interpretation

Game records, settings, puzzle progress and cached reviews live in your local [data folder](docs/guide.md#engine-and-data-settings). Account sync contacts the chess platforms. Downloads, update checks, connectivity checks and some endgame lookups can also use the network. Hosted coaching sends your question and relevant chess context to the selected provider. Automatic AI summaries are off by default.

The estimated rating is a **single-game approximation**. It ignores both players’ published ratings. Accuracy and Brilliant labels can differ from other services. Use this tool to review completed games.

- [Setup, optional AI, MCP, backups and upgrades](docs/guide.md)
- [Accuracy, evaluation, estimated ratings and cache behavior](docs/review.md)
- [Local explanations, sacrifice criteria and library sync](docs/move-coach.md)
- [Public examples and expected results](docs/examples/README.md)
- [Development, testing and pull requests](CONTRIBUTING.md)

## Credits and license

The original application was created by [Dmitri Demler](https://github.com/DimaPdemler). Thanks to [riskydissonance](https://github.com/riskydissonance) and [Leland Olney](https://github.com/JohnnyPrimus) for the Chess.com integration, and to the [upstream contributors](https://github.com/Chess-analysis-mcp/tintins-chess-analysis/graphs/contributors). This fork is maintained by [FloopyG](https://github.com/FloopyG).

The project includes the original [MIT license](LICENSE). Third-party software and data retain their own licenses. The board uses [Chessground](https://github.com/lichess-org/chessground) and [chess.js](https://github.com/jhlywa/chess.js). The Python server uses [python-chess](https://python-chess.readthedocs.io/), [FastAPI](https://fastapi.tiangolo.com/), [Uvicorn](https://www.uvicorn.org/), [Pydantic](https://docs.pydantic.dev/) and the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk). [Stockfish](https://stockfishchess.org/) runs as a separate executable. Opening names and tactics come from [Lichess openings](https://github.com/lichess-org/chess-openings) and the [Lichess puzzle database](https://database.lichess.org/#puzzles).

This independent fork is unaffiliated with Chess.com, Lichess, Stockfish, OpenAI or Anthropic.
