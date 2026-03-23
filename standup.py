#!/usr/bin/env python3

import json
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path
from formatter import format_output

CONFIG_PATH = Path(__file__).parent / "config.json"

def load_config():
    if not CONFIG_PATH.exists():
        print("config.json not found. Copy config.json and fill in your details.")
        sys.exit(1)
    with open(CONFIG_PATH) as f:
        return json.load(f)

def get_commits(repo_path, author, since):
    try:
        result = subprocess.run(
            [
                "git", "log",
                f"--since={since}",
                f"--author={author}",
                "--pretty=format:%s",
                "--all"
            ],
            cwd=repo_path,
            capture_output=True,
            text=True,
            timeout=10
        )
        commits = [line.strip() for line in result.stdout.splitlines() if line.strip()]
        return commits
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return []

def run():
    config = load_config()
    author = config.get("author", "")
    repos = config.get("repos", [])
    hours = config.get("hours_back", 24)
    output_format = config.get("format", "plain")

    since = (datetime.now() - timedelta(hours=hours)).strftime("%Y-%m-%d %H:%M:%S")

    results = {}
    for repo in repos:
        path = Path(repo).expanduser()
        if not path.exists():
            print(f"Warning: repo path not found: {repo}")
            continue
        name = path.name
        commits = get_commits(path, author, since)
        if commits:
            results[name] = commits

    if not results:
        print("No commits found in the given time range.")
        return

    print(format_output(results, output_format, hours))

if __name__ == "__main__":
    run()
