# /// script
# requires-python = ">=3.12"
# dependencies = ["packaging==26.4"]
# ///
"""Commits and tags every version of Nagg on PyPI that is newer than the current one."""

import json
import re
import subprocess
import urllib.request
from pathlib import Path

from packaging.version import Version

PYPROJECT = Path("pyproject.toml")
README = Path("README.md")


def main() -> None:
    match = re.search(r'"nagg==(.+?)"', PYPROJECT.read_text())
    assert match is not None
    current_version = Version(match[1])

    with urllib.request.urlopen("https://pypi.org/pypi/nagg/json") as response:
        releases = json.load(response)["releases"]
    versions = sorted(Version(version) for version, files in releases.items() if files)

    for version in versions:
        if version <= current_version:
            continue
        replace(PYPROJECT, r'"nagg==.+?"', f'"nagg=={version}"')
        replace(README, r"rev: .+", f"rev: {version}")
        subprocess.run(
            ["git", "commit", "-am", f"Update Nagg to {version}"], check=True
        )
        subprocess.run(["git", "tag", str(version)], check=True)


def replace(path: Path, pattern: str, replacement: str) -> None:
    path.write_text(re.sub(pattern, replacement, path.read_text()))


if __name__ == "__main__":
    main()
