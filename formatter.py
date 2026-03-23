from datetime import datetime

def format_output(results, fmt, hours_back):
    date_str = datetime.now().strftime("%A, %B %d %Y")
    lines = []

    if fmt == "markdown":
        lines.append(f"## Standup — {date_str}")
        lines.append(f"*Last {hours_back}h of commits*")
        lines.append("")
        for repo, commits in results.items():
            lines.append(f"**{repo}**")
            for c in commits:
                lines.append(f"- {c}")
            lines.append("")

    elif fmt == "clipboard":
        lines.append(f"Standup {date_str}")
        lines.append("")
        for repo, commits in results.items():
            lines.append(f"[{repo}]")
            for c in commits:
                lines.append(f"  - {c}")
            lines.append("")

    else:
        lines.append(f"Standup / {date_str}")
        lines.append(f"Last {hours_back}h\n")
        for repo, commits in results.items():
            lines.append(f"{repo}:")
            for c in commits:
                lines.append(f"  {c}")
            lines.append("")

    return "\n".join(lines).strip()
