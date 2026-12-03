# Set Review Desk

A small local web app for collecting and comparing Magic: The Gathering set-review grades from several raters, with card list, tier list and color-stat views.

## Run

```
python server.py
```

Then open http://localhost:8017. Grades are saved to `data.json` next to the server (the previous version is kept as `data.json.bak`).

## Files

- `index.html`: the whole app (UI and logic).
- `server.py`: serves the page and reads/writes `data.json`. Standard library only.
- `data.json`: saved sets, raters and grades.
- `imports/`: pasted grade lists used to import raters.
- `check.js`: self-check for the app's pure logic. Run with `node check.js`.

## License

The code is under the MIT License, see [LICENSE](LICENSE). The review text and grades in `imports/` and `data.json` belong to their original authors and are not covered by it.
