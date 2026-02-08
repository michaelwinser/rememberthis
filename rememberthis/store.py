from datetime import datetime, timezone
from pathlib import Path


def append_entry(path: Path, text: str) -> str:
    """Append a timestamped entry to the log file. Returns the formatted line."""
    path.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    line = f"{timestamp} {text}"
    with open(path, "a") as f:
        f.write(line + "\n")
    return line


def read_log(path: Path) -> str:
    """Return full file contents as a string, or empty string if file doesn't exist."""
    if not path.exists():
        return ""
    return path.read_text()


def read_entries(path: Path) -> list[str]:
    """Return list of non-empty lines from the log file."""
    content = read_log(path)
    if not content:
        return []
    return [line for line in content.splitlines() if line.strip()]
