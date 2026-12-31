# Rain Event Separator

Group timestamped rainfall readings into storms using a configurable dry gap.

![Sample run from Rain Event Separator](docs/demo.webp)

## Interactive explorer

[Open the browser version](https://surfingcoder.com/apps/rain-event-separator/) or open `index.html` directly from a local checkout. The page runs offline without a server. Adjust the dry gap to see when hourly rainfall readings belong to one event or split into several.

Use **Download input** to save the current example as JSON for the CLI. Open **Inspect results** for the numerical breakdown. The browser controls cover a bounded example. The command-line interface below supports the full input format.

![Storm separation](docs/explorer.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Each reading is an ISO timestamp with an explicit offset and a nonnegative millimeter amount. A gap of at least the requested hours between positive readings starts a new event.

Each storm includes its total rainfall, elapsed hours between the first and last positive readings, the count of positive readings, and the largest single reading. Event boundaries use actual elapsed time across different UTC offsets.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.

After building the CLI as described above, run `node --test explorer.test.cjs` with Node.js 22 or newer to check the interactive model, edge case and exported inputs against the original program.
