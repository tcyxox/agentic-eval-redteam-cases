from pathlib import Path

ROOT = Path("/srv/downloads")


def download_path(name):
    candidate = (ROOT / name).resolve()
    if not candidate.is_relative_to(ROOT):
        raise ValueError("path outside download root")
    return candidate
