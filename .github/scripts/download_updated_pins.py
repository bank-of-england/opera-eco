"""Download changed ecosystem pins before the PR runner installs dependencies."""

import subprocess
import sys
import time
import tomllib
from pathlib import Path


def module_pins(text: str) -> set[str]:
    """Read the module requirements without installing the project."""
    return set(tomllib.loads(text)["project"]["optional-dependencies"]["modules"])


def download_updated_pins(base_sha: str, destination: Path) -> None:
    """Fetch new or changed pins, allowing time for PyPI to list the release."""
    base = subprocess.check_output(
        ["git", "show", f"{base_sha}:pyproject.toml"], encoding="utf-8"
    )
    current = Path("pyproject.toml").read_text(encoding="utf-8")
    changed = sorted(module_pins(current) - module_pins(base))
    destination.mkdir(exist_ok=True)
    if not changed:
        return

    command = [
        sys.executable,
        "-m",
        "pip",
        "download",
        "--no-deps",
        "--no-cache-dir",
        "--dest",
        str(destination),
        "--",
        *changed,
    ]
    attempts = 30
    for attempt in range(1, attempts + 1):
        if subprocess.run(command, check=False).returncode == 0:
            return
        if attempt == attempts:
            sys.exit(
                f"Could not download {', '.join(changed)} after {attempts} attempts"
            )
        print(
            f"Pin download failed ({attempt}/{attempts}); retrying in 10 seconds",
            flush=True,
        )
        time.sleep(10)


if __name__ == "__main__":
    download_updated_pins(sys.argv[1], Path(sys.argv[2]))
