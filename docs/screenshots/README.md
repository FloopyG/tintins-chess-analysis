# Review screenshots

[Desktop review](review.png) and [phone layout](phone.png) show the same position in the [Opera Game](../examples/opera-game.pgn) after White plays 10.Nxb5. Both use a local review by Stockfish 19 at depth 16.

To refresh them, choose a [separate data folder](../guide.md#engine-and-data-settings) without linked accounts. From the project root, run the following command.

```sh
uv run python scripts/run_web.py docs/examples/opera-game.pgn white
```

Select 10.Nxb5 in the strip, leave Report open, let the animation settle, and capture the browser content at 1380 × 1016 and 510 × 1060. Verify the entire board is visible. Check the images for personal account names, pairing links and unrelated browser content before committing.

The other images in this directory belong to the original project’s website and show an earlier interface.
