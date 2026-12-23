# One-Line Cheeseburger Recipe

[![make.fun competition](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/linjiangyu52-coder/one-line-cheeseburger-p813/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/linjiangyu52-coder/one-line-cheeseburger-p813/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

An entry for the [One-Line Cheeseburger Recipe](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
competition on make.fun: a tiny program that writes one line of at most 160
characters — a McDonald's-style cheeseburger recipe — to `/output/entry.txt`.

The line keeps the classic build in cooking order: a steam-toasted soft plain
bun, a thin 45g beef patty seared with lacy edges, American cheese melted over
it, 2 dill pickles, diced onion, ketchup and mustard, then a one-minute wrap
to steam it all together.

## Run

```sh
python3 main.py
```

This writes the recipe to `/output/entry.txt` (158 characters, one line) and
prints it. The program checks the line against the 160-character limit and the
classic ingredients before writing, and fails loudly if either is off.

## License

MIT — see [LICENSE](LICENSE).
