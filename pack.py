"""Validate and package the scores with stable names, ordering and timestamps."""

import hashlib
import json
import re
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parent
MB = 1024**2


def validate(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not (data["format"] == "pianora-1" and data["id"] == path.stem
            and re.fullmatch("[a-z0-9-]{1,64}", path.stem)):
        raise ValueError(f"Invalid format or id in {path}")
    for field, limit in (("title", 100), ("author", 100), ("kind", 32)):
        text = data[field]
        if not isinstance(text, str) or not text.strip() or len(text) > limit:
            raise ValueError(f"Invalid {field} in {path}")
    notes, length = data["notes"], data["length"]
    if not (0 < length <= 3600000 and 0 < len(notes) <= 50000
            and path.stat().st_size <= 2 * MB):
        raise ValueError(f"Score exceeds limits in {path}")
    last = 0
    for i, row in enumerate(notes):
        pitch, start, end, *extra = row
        velocity = extra[0] if extra else 100
        ring = extra[1] if len(extra) == 2 else end
        if not (type(pitch) is int and 21 <= pitch <= 108 and len(extra) <= 2
                and last <= start < end <= ring <= length and 1 <= velocity <= 127
                and (i < 128 or start - notes[i-128][1] >= 1000)):
            raise ValueError(f"Invalid note {i} in {path}")
        last = start


def main():
    paths = sorted((ROOT / "library").glob("*.json"))
    if not 1 <= len(paths) <= 256 or sum(p.stat().st_size for p in paths) > 16 * MB:
        raise ValueError("Invalid library size")
    for path in paths:
        validate(path)
    archive = ROOT / "pianora-library.zip"
    with ZipFile(archive, "w") as output:
        for path in paths + [ROOT / "README.md"]:
            info = ZipInfo(path.name)
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            output.writestr(info, path.read_bytes(), compress_type=ZIP_DEFLATED)
    print(len(paths), "scores")
    print(hashlib.sha256(archive.read_bytes()).hexdigest(), archive.name)


if __name__ == "__main__":
    main()
