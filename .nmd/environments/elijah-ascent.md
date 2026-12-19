# Test environment — `elijah-ascent`

Vanilla JavaScript ES modules with no dependencies and no build step. The logic suites run on the
machine's `node`, 20 or newer, using its built-in test runner. The game is served as static files for
screenshots and play.

## spin-up

```sh
python3 -m http.server 8173 --bind 127.0.0.1
```

Serves the repository root; the game is at `http://127.0.0.1:8173/index.html`, and
`index.html?scene=<id>` or `index.html?stage=<id>` boots straight into a scene or stage (contract C1).

## image

none — the machine's `node` and `python3`.

## unit

```sh
node --test
```

## integration

none — there is no service to integrate with.

## full

none — the unit suite is the whole automated suite; rendered behaviour is judged from screenshots.

## teardown

Stop the static server started in spin-up.
