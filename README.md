# Pell Recurrence Table

Find the smallest positive solution of a Pell equation and generate an exact sequence of larger integer solutions.

![Sample run from Pell Recurrence Table](docs/demo.webp)

## Interactive explorer

[Open the browser version](https://surfingcoder.com/apps/pell-recurrence-table/) or open `index.html` directly from a local checkout. The page runs offline without a server. Explore x² − d y² = ±1. Compare the size of successive solutions and inspect each exact pair.

Use **Download input** to save the current example as JSON for the CLI. Open **Inspect results** for the numerical breakdown. The browser controls cover a bounded example. The command-line interface below supports the full input format.

![Growth of exact solutions](docs/explorer.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Set `d` to a nonsquare integer from 2 through 10,000 and `count` to 1 through 20. The report solves x² − d·y² = 1 with positive x and y. Coordinates are decimal strings to preserve large integers in JSON. Continued-fraction convergents find the fundamental solution, and multiplication by that solution generates each following pair.

Set `norm` to `-1` to solve x² − d·y² = −1. For example, use `{"d":13,"count":3,"norm":-1}` to start at (18, 5). If the negative equation has no solution, the report returns a null fundamental solution and an empty list.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and exercises the additional inputs and edge cases.

After building the CLI as described above, run `node --test explorer.test.cjs` with Node.js 22 or newer to check the interactive model, edge case and exported inputs against the original program.
