# git-standup

Scans your local git repos and generates a ready-to-paste daily standup summary from your commit history. No internet, no accounts, no integrations.

## Requirements

Python 3.6 or higher. No external dependencies.

## Setup

Clone the repo and edit `config.json`:

```json
{
  "author": "Your Name",
  "hours_back": 24,
  "format": "plain",
  "repos": [
    "~/projects/my-app",
    "~/projects/another-repo"
  ]
}
```

`author` should match the name in your git config (`git config user.name`).

`format` can be `plain`, `markdown`, or `clipboard`.

Run the install script to optionally set up a daily cron job:

```bash
bash install.sh
```

## Usage

```bash
python3 standup.py
```

Example output (plain):

```
Standup / Monday, March 23 2026
Last 24h

my-app:
  fix auth token expiry bug
  refactor user settings page

another-repo:
  add rate limiting to API
```

## Output Formats

`plain` prints clean readable text to the terminal.

`markdown` formats with headers and bullet points, useful for Notion or GitHub comments.

`clipboard` uses a compact format suited for pasting into Slack or Discord.

## Tips

Set `hours_back` to `48` or `72` to cover weekends or longer gaps between standups.

Add as many repo paths as you want in the `repos` array. Paths that don't exist are skipped with a warning.

## License

MIT
