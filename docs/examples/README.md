# Try a historical position

These PGNs contain public chess moves and positions without embedded engine annotations. The move grades are produced by the local reviewer. Importing examples through the board saves them to your library, so use a [separate data folder](../guide.md#engine-and-data-settings) if you want to keep practice games out of your profile.

## A complete game

Run the following command from the project folder after [setup](../guide.md#choose-a-setup).

```sh
uv run python scripts/run_web.py docs/examples/opera-game.pgn white
```

In the [Opera Game](opera-game.pgn), Morphy offers a knight on **10.Nxb5**. Select the move, then play through **10…cxb5 11.Bxb5+**. The opened line lets White develop the attack with check. Compare that moment with **16.Qb8+**, where other moves were already winning. Under the fork’s criteria, an elegant finish may receive Best even when it sacrifices a queen.

## Four short studies

Open **Games → Paste PGN → Upload .pgn** and select [brilliant-positions.pgn](brilliant-positions.pgn). Each excerpt begins immediately before the sacrifice and shows its acceptance. The `SetUp` and `FEN` tags specify a custom starting position. A result of `*` means the excerpt ends before the game does.

| Study | Move | What to look for |
| --- | --- | --- |
| [Byrne–Fischer, 1956](https://www.chess.com/article/view/the-game-of-the-century) | 17…Be6 | Black leaves the queen on b6 under attack and gains a series of checks after its capture. |
| [Kasparov–Topalov, 1999](https://www.chessage.com/famous-games/kasparovs-immortal) | 24.Rxd4 | Capturing the rook opens lines toward Black’s king. Black can also decline. |
| [Morphy and the Opera Game, 1858](https://www.greychess.com/chess-lessons/famous-games/opera-game) | 10.Nxb5 | The c-pawn moves off the diagonal if Black takes the knight. |
| [Anderssen–Dufresne, 1852](https://www.chessage.com/famous-games/evergreen-game) | 21.Qxd7+ | Accepting the queen draws the king into a forced mate. |

The expected labels are checked by [the Stockfish regression tests](../../tests/test_brilliance_stockfish.py) at depth 20 with an independent depth-18 verification. Engines and search settings can disagree. A two-ply excerpt is too short to judge either player’s ability.

[How the Brilliant label works](../move-coach.md#brilliant-moves) · [Project home](../../README.md)
